// Tabular backups and the training loop. Python supplies both transition tables
// and independent per-interaction random draws; diagnostics never enter targets.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <random>
#include <set>
#include <utility>
#include <vector>

#ifdef _WIN32
#define EXPORT extern "C" __declspec(dllexport)
#else
#define EXPORT extern "C"
#endif

namespace {
constexpr int S = 54, K = 4*S, F = 12;
enum Method { QLEARN, DYNA, PLUS, PS, ADAPT, ADAPT_PLUS, EMPIRICAL, PS_PLUS,
              UNIFORM_GATED, FIXED_RANK };
struct Config {
    int method, n;
    double theta, conf_min, kappa, alpha, gamma, ema, bonus_cap;
};

struct Agent {
    Config c;
    std::mt19937 rng;
    int t = 0, goal;
    std::array<double,K> q{}, confidence{}, queued{};
    std::array<int,K> next{}, last{}, observations{};
    std::array<bool,K> experienced{};
    std::array<double,S> value{};
    std::array<std::vector<int>,S> pred;
    std::array<std::vector<std::pair<int,int>>,K> counts;
    std::vector<int> pairs;
    std::set<std::pair<double,int>> heap;
    int plans=0, draws=0, mismatches=0, comparisons=0, count_entries=0;
    double mismatch_mass=0, frozen_mass=0;
    int frozen_plans=0, backup_terms=0;

    Agent(Config cfg, int g, uint32_t seed): c(cfg), rng(seed), goal(g) {
        next.fill(-1);
        confidence.fill(1);
    }
    bool bonus() const {return c.method==PLUS || c.method==ADAPT_PLUS || c.method==PS_PLUS;}
    bool gated() const {return c.method==ADAPT || c.method==ADAPT_PLUS || c.method==UNIFORM_GATED;}
    bool ranked() const {return c.method>=PS && c.method!=UNIFORM_GATED;}
    double outcome(int z) const {return z==goal ? 1. : c.gamma*value[z];}
    double delta(int k) const {
        double y=0;
        if (c.method==EMPIRICAL) {
            for (auto [z,num]:counts[k]) y+=num*outcome(z);
            y/=observations[k];
        } else y=outcome(next[k]);
        if (bonus() && (!gated() || confidence[k]>=c.conf_min)) {
            double b=c.kappa*std::sqrt(double(t-last[k]));
            y+=c.method==PLUS ? b : std::min(b,c.bonus_cap);
        }
        return y-q[k];
    }
    double weight(int k) const {return gated() ? confidence[k] : 1.;}
    bool allowed(int k) const {return !gated() || confidence[k]>=c.conf_min;}
    void schedule(int k) {
        if (queued[k]>0) heap.erase({-queued[k],k});
        queued[k]=0;
        if (!allowed(k)) return;
        double p=weight(k)*std::abs(delta(k));
        if (p>c.theta) {
            queued[k]=p;
            heap.insert({-p,k});
        }
    }
    void add_pred(int z,int k) {pred[z].push_back(k);}
    void redirect(int k,int z) {
        if (next[k]==z) return;
        if (next[k]<0) pairs.push_back(k);
        else if (ranked() && c.method!=EMPIRICAL) {
            auto &v=pred[next[k]];
            v.erase(std::find(v.begin(),v.end(),k));
        }
        next[k]=z;
        if (ranked() && c.method!=EMPIRICAL) add_pred(z,k);
    }
    void update(int k,double increment) {
        int s=k/4;
        q[k]+=increment;
        double v=*std::max_element(q.begin()+4*s,q.begin()+4*s+4);
        if (v==value[s]) return;
        value[s]=v;
        if (ranked()) for (int i:pred[s]) schedule(i);
    }
    void observe(int k,int z,bool freeze) {
        ++t;
        if (c.method==QLEARN) {
            update(k,c.alpha*(outcome(z)-q[k]));
            return;
        }
        if (experienced[k] && next[k]>=0) {
            ++comparisons;
            bool match=next[k]==z; // reward and termination are determined by z
            mismatches+=!match;
            confidence[k]+=(double(match)-confidence[k])*c.ema;
        }
        last[k]=t;
        if (!freeze) {
            if (bonus() && next[k]<0) {
                for (int i=(k/4)*4;i<(k/4)*4+4;++i)
                    if (next[i]<0) {redirect(i,k/4); if (ranked()) schedule(i);}
            }
            redirect(k,z);
            if (c.method==EMPIRICAL) {
                auto &v=counts[k];
                auto it=std::find_if(v.begin(),v.end(),[z](auto x){return x.first==z;});
                if (it==v.end()) {
                    v.push_back({z,1}); ++count_entries; add_pred(z,k);
                } else ++it->second;
                ++observations[k];
            }
        }
        experienced[k]=true;
        update(k,c.alpha*(outcome(z)-q[k]));
        if (ranked() && next[k]>=0) schedule(k);
        // One cyclic candidate per real interaction brings aging bonuses
        // back to a dormant queue without scanning every modeled action.
        if (bonus() && ranked() && !pairs.empty()) schedule(pairs[(t-1)%pairs.size()]);
    }
    void plan(const int* moves,double slip,bool frozen) {
        if (!c.n || pairs.empty()) return;
        std::uniform_int_distribution<int> pick(0,int(pairs.size())-1);
        for (int i=0;i<c.n;++i) {
            int k;
            if (ranked() && !heap.empty()) {
                auto it=heap.begin(); k=it->second;
                heap.erase(it); queued[k]=0;
            } else if (ranked() && c.method!=FIXED_RANK) break;
            else k=pairs[pick(rng)];
            ++draws;
            double d=delta(k);
            if (!allowed(k) || (c.method==UNIFORM_GATED && weight(k)*std::abs(d)<=c.theta)) continue;
            if (ranked() && c.method!=FIXED_RANK && weight(k)*std::abs(d)<=c.theta) continue;
            if (c.method!=EMPIRICAL) {
                int a=k%4, s=k/4, z=next[k];
                double wrong=(1-slip)*(moves[k]!=z)
                    + slip*.5*((moves[4*s+(a+1)%4]!=z)+(moves[4*s+(a+3)%4]!=z));
                mismatch_mass+=wrong;
                if (frozen) frozen_mass+=wrong;
            }
            ++plans;
            backup_terms+=c.method==EMPIRICAL ? int(counts[k].size()) : 1;
            if (frozen) ++frozen_plans;
            update(k,c.alpha*weight(k)*d);
            if (ranked()) schedule(k); // relaxed backup can leave a residual
        }
    }
    int greedy(int s) const {
        auto first=q.begin()+4*s;
        return int(std::max_element(first,first+4)-first);
    }
    int action(int s,const double *u) const {
        if (u[0]<.1) return int(u[1]*4);
        int ties[4], n=0;
        for(int a=0;a<4;++a) if(q[4*s+a]==value[s]) ties[n++]=a;
        return ties[int(u[1]*n)];
    }
};
}

EXPORT void* make_agent(Config c,int goal,uint32_t seed) {return new Agent(c,goal,seed);}
EXPORT void free_agent(void* p) {delete static_cast<Agent*>(p);}
EXPORT void learn(void* p,int k,int z,int frozen,const int* moves,double slip) {
    auto &a=*static_cast<Agent*>(p);
    a.observe(k,z,frozen); a.plan(moves,slip,frozen);
}
EXPORT double inspect_agent(void* p,int k,int field) {
    auto &a=*static_cast<Agent*>(p);
    switch(field) {
    case 0:return a.q[k]; case 1:return a.confidence[k]; case 2:return a.plans;
    case 3:return a.next[k]; case 4:return a.queued[k]; case 5:return a.value[k/4];
    case 6:return a.pred[k/4].size(); case 7:return a.backup_terms;
    case 8:return a.mismatch_mass; default:return a.count_entries;
    }
}

// One F-column row per checkpoint. Greedy policies are exported separately.
EXPORT void train(Config cfg,uint32_t seed,const int* moves,const double* noise,
    int start,int goal,int cap,int budget,int change,int lag,double slip,
    int stride,double *trace,uint8_t *policies,int *events) {
    Agent a(cfg,goal,seed);
    int s=start, age=0, goals=0, truncs=0, discovery=-1, opened=-1;
    for(int t=0;t<budget;++t) {
        bool post=t>=change, freeze=post && t<change+lag;
        const int *table=moves+post*K;
        const double *u=noise+3*t;
        int act=a.action(s,u), k=4*s+act;
        int offset=u[2]<slip*.5 ? 1 : u[2]<slip ? 3 : 0;
        int real_action=(act+offset)%4;
        int z=table[4*s+real_action];
        if(post && moves[k]!=table[k]) {
            if(discovery<0) discovery=t+1;
            if(opened<0 && table[k]!=s) opened=t+1;
        }
        a.observe(k,z,freeze); a.plan(table,slip,freeze);
        s=z; ++age;
        if(z==goal || age==cap) {
            goals+=z==goal; truncs+=z!=goal; age=0; s=start;
        }
        if((t+1)%stride==0) {
            int row=(t+1)/stride-1;
            double *r=trace+row*F;
            r[0]=goals; r[1]=a.plans; r[2]=a.mismatch_mass; r[3]=a.frozen_plans;
            r[4]=a.frozen_mass; r[5]=a.draws; r[6]=truncs; r[7]=a.pairs.size();
            r[8]=a.count_entries; r[9]=a.mismatches; r[10]=a.comparisons;
            r[11]=a.backup_terms;
            for(int j=0;j<S;++j) policies[row*S+j]=a.greedy(j);
        }
    }
    events[0]=discovery; events[1]=opened;
}


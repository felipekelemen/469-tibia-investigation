// Permutation-only attack with unknown word boundaries inside decimal frames.
// No plaintext, fixture key or semantic gloss enters this optimizer.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <limits>
#include <numeric>
#include <random>
#include <vector>
using Key=std::array<int,26>;
struct R45Engine {
 const int *data,*lengths,*starts,*children; const double *table,*terminal;
 int frames,nq,n=0; double unknown;
 Key key; std::vector<int> plain; std::vector<double> dp;
 std::array<std::array<std::vector<int>,26>,26> affected;
 R45Engine(const int*d,const int*l,int f,const int*s,int q,const double*t,const int*c,const double*v,double u):
  data(d),lengths(l),starts(s),children(c),table(t),terminal(v),frames(f),nq(q),unknown(u) {
  int longest=0;for(int i=0;i<f;i++){n+=l[i];longest=std::max(longest,l[i]);}
  plain.resize(n);dp.resize(longest+1);std::iota(key.begin(),key.end(),0);
  for(int a=0;a<26;a++)for(int b=a+1;b<26;b++)for(int g=0;g<q;g++){
   int j=s[g];bool hit=false;for(int k=0;k<4;k++)hit|=(d[j+k]==a||d[j+k]==b);
   if(hit)affected[a][b].push_back(g);
  }
 }
 double gram(int g)const{int j=starts[g];return table[((key[data[j]]*26+key[data[j+1]])*26+key[data[j+2]])*26+key[data[j+3]]];}
 double quad()const{double s=0;for(int g=0;g<nq;g++)s+=gram(g);return s;}
 double lex(){
  for(int i=0;i<n;i++)plain[i]=key[data[i]];
  int off=0;double sum=0;
  for(int f=0;f<frames;f++){
   int size=lengths[f];std::fill(dp.begin(),dp.begin()+size+1,-1e100);dp[0]=0;
   for(int i=0;i<size;i++){
    dp[i+1]=std::max(dp[i+1],dp[i]+unknown);
    int node=0;
    for(int j=i;j<size;j++){
     node=children[node*26+plain[off+j]];if(node<0)break;
     if(std::isfinite(terminal[node]))dp[j+1]=std::max(dp[j+1],dp[i]+terminal[node]);
    }
   }
   sum+=dp[size];off+=size;
  }
  return sum;
 }
};
extern "C" int r45_solve(const int*d,const int*l,int frames,const int*s,int nq,const double*t,
 const int*c,const double*v,double unknown,uint64_t seed,int restarts,int steps,int elites,
 int passes,double max_temp,double weight,int*out,double*stats){
 if(frames<1||nq<1||restarts<1||steps<1||elites<1||elites>restarts||passes<0||max_temp<=0||weight<0)return -1;
 R45Engine e(d,l,frames,s,nq,t,c,v,unknown);std::mt19937_64 rng(seed);
 auto uni=[&](){return (rng()>>11)*0x1.0p-53;};auto ri=[&](int m){return int(rng()%m);};
 std::vector<std::pair<double,Key>> pool;Key global=e.key;double global_score=-1e100;
 long accepted=0;
 for(int r=0;r<restarts;r++){
  std::iota(e.key.begin(),e.key.end(),0);
  if(r%4==3){e.key=global;for(int j=0;j<5;j++)std::swap(e.key[ri(26)],e.key[ri(26)]);}
  else for(int j=25;j>0;j--)std::swap(e.key[j],e.key[ri(j+1)]);
  double current=e.quad(),best=current;Key saved=e.key;
  for(int i=0;i<steps;i++){
   int a=ri(26),b=ri(26);if(a==b)continue;if(a>b)std::swap(a,b);
   auto &affected=e.affected[a][b];if(affected.empty())continue;
   double before=0,after=0;for(int g:affected)before+=e.gram(g);
   std::swap(e.key[a],e.key[b]);for(int g:affected)after+=e.gram(g);
   double delta=after-before;int cycle=std::min(1,int(2LL*i/steps));
   double phase=double((2LL*i)%steps)/steps;
   double temp=std::max(0.15,max_temp*std::pow(0.5,cycle)*std::pow(0.015,phase));
   if(delta>=0||uni()<std::exp(std::max(-700.,delta/temp))){
    current+=delta;accepted++;if(current>best){best=current;saved=e.key;}
   }else std::swap(e.key[a],e.key[b]);
  }
  e.key=saved;
  // Complete swap neighborhoods, fixed pass cap; no claim of global optimality.
  for(int pass=0;pass<8;pass++){
   double bestscore=e.quad();int ba=-1,bb=-1;
   for(int a=0;a<26;a++)for(int b=a+1;b<26;b++){
    std::swap(e.key[a],e.key[b]);double value=e.quad();std::swap(e.key[a],e.key[b]);
    if(value>bestscore+1e-10){bestscore=value;ba=a;bb=b;}
   }
   if(ba<0)break;std::swap(e.key[ba],e.key[bb]);
  }
  double exact=e.quad();pool.push_back({exact,e.key});
  if(exact>global_score){global_score=exact;global=e.key;}
 }
 std::sort(pool.begin(),pool.end(),[](auto&a,auto&b){return a.first!=b.first?a.first>b.first:a.second<b.second;});
 std::vector<Key> unique;
 for(auto &item:pool){
  bool duplicate=false;
  for(auto &key:unique){bool same=true;for(int j=0;j<e.n;j++)same&=(key[d[j]]==item.second[d[j]]);if(same){duplicate=true;break;}}
  if(!duplicate)unique.push_back(item.second);if((int)unique.size()==elites)break;
 }
 int count=0;
 for(auto &key:unique){
  e.key=key;double current=e.quad()+weight*e.lex();int completed=0;
  for(int pass=0;pass<passes;pass++){
   double bestscore=current;int ba=-1,bb=-1;
   for(int a=0;a<26;a++)for(int b=a+1;b<26;b++){
    std::swap(e.key[a],e.key[b]);double value=e.quad()+weight*e.lex();std::swap(e.key[a],e.key[b]);
    if(value>bestscore+1e-10){bestscore=value;ba=a;bb=b;}
   }
   if(ba<0)break;std::swap(e.key[ba],e.key[bb]);current=bestscore;completed++;
  }
  for(int j=0;j<26;j++)out[count*26+j]=e.key[j];
  stats[count*4]=e.quad();stats[count*4+1]=e.lex();stats[count*4+2]=completed;stats[count*4+3]=current;
  count++;
 }
 return count;
}

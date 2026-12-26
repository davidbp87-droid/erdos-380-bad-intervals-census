#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){long X=atol(argv[1]);long LIM=X+100000;
int*gpf=calloc(LIM+1,sizeof(int));unsigned char*expv=calloc(LIM+1,1);int*primes=malloc(sizeof(int)*(LIM/10+100));long pc=0;
gpf[1]=1;
for(long i=2;i<=LIM;i++){if(gpf[i]==0){primes[pc++]=i;gpf[i]=i;expv[i]=1;}
 for(long j=0;j<pc;j++){long p=primes[j]; if(i*p>LIM)break; gpf[i*p]=gpf[i]>p?gpf[i]:p;
   if(p==gpf[i]){expv[i*p]=expv[i]+1;break;} else expv[i*p]=expv[i];}}
/* expv[m] = exponent of gpf[m] in m : check linear sieve logic for p<gpf[i] case: gpf unchanged, exp unchanged ok; p>gpf[i]: cannot happen before break? primes increasing, break at p==spf? Wait gpf[i] is largest, not smallest. Bug risk. */
char*cov=calloc(LIM+1,1);
long u=2;while(u<=LIM){if(gpf[u]==u){u++;continue;}long v=u;while(v+1<=LIM&&gpf[v+1]!=v+1)v++;
 for(long a=u;a<=v;a++){int pm=0,ex=0;for(long b=a;b<=v;b++){int g=gpf[b];if(g>pm){pm=g;ex=expv[b];}else if(g==pm)ex+=expv[b];
   if(ex>=2)for(long t=a;t<=b;t++)cov[t]=1;}}
 u=v+1;}
long B=0,Bp=0;FILE*o=fopen("results380.txt","w");
for(long n=2;n<=X;n++){if(cov[n])B++;if(expv[n]>=2)Bp++;
 if(n==10||n==100||n==1000||n==10000||n==100000||n==1000000||n==10000000||n==100000000){printf("%ld %ld %ld %ld\n",n,B,Bp,B-Bp);fprintf(o,"%ld %ld %ld %ld\n",n,B,Bp,B-Bp);}}
fclose(o);printf("done X=%ld B=%ld Bp=%ld\n",X,B,Bp);}

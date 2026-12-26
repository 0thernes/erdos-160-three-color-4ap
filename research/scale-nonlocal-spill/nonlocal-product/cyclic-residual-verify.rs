use std::{fs,env};
const K:usize=18;const Q:i32=127;const S:usize=9;const START:u16=1<<4;
fn idx(a:i32,b:i32)->usize{assert!((-1..=1).contains(&a)&&(-1..=1).contains(&b));((a+1)*3+b+1)as usize}
fn step(mut z:u16,mat:&[u16])->u16{let mut out=0;while z!=0{let i=z.trailing_zeros()as usize;z&=z-1;out|=mat[i];}out}
fn main(){
 let a:Vec<String>=env::args().collect();let c=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|x|x.parse::<usize>().unwrap()).collect::<Vec<_>>();
 let mut pats=Vec::new();for i in 0..4{for j in 0..4{for r in 0..4{for s in r+1..4{if i!=j&&!((i==r&&j==s)||(i==s&&j==r)){pats.push((i,j,r,s));}}}}}let p=pats.len();assert_eq!(p,60);
 let mut pair=vec![0u16;p*K*K*S];let mut quad=vec![0u16;K*K*K*K*S];let mut transitions=0u64;
 for k in -1..=1{for l in -1..=1{let src=idx(k,l);
  for z0 in 0..Q{for z1 in 0..Q{
   let z2=(2*z1-z0-k).rem_euclid(Q);let kp=(z0-2*z1+z2+k)/Q;
   let z3=(2*z2-z1-l).rem_euclid(Q);let lp=(z1-2*z2+z3+l)/Q;
   assert_eq!((z0-2*z1+z2+k)%Q,0);assert_eq!((z1-2*z2+z3+l)%Q,0);let dst=idx(kp,lp);
   let z=[z0,z1,z2,z3].map(|x|c[x as usize]);let key=z.iter().fold(0,|u,&v|u*K+v);
   quad[key*S+src]|=1<<dst;transitions+=1;
   for (j,&(i0,i1,r,s)) in pats.iter().enumerate(){if z[r]==z[s]{let key=z[i0]*K+z[i1];pair[(j*K*K+key)*S+src]|=1<<dst;}}
  }}
 }}
 let mut finish=vec![0u16;p*K*K];
 for j in 0..p{for z in 0..K*K{for i in 0..S{if pair[(j*K*K+z)*S+i]!=0{finish[j*K*K+z]|=1<<i;}}}}
 let get=|j:usize,z:usize,mask:u16|step(mask,&pair[(j*K*K+z)*S..(j*K*K+z+1)*S]);
 let mut one=vec![0u16;K*K*p];for z in 0..K*K{for j in 0..p{one[z*p+j]=get(j,z,START);}}
 let mut m2=Vec::new();let mut m3=Vec::new();
 for z0 in 0..K*K{for z1 in 0..K*K{
  let x=z0/K+K*(z1/K);let y=z0%K+K*(z1%K);
  let st=(0..p).map(|j|get(j,z1,one[z0*p+j])).collect::<Vec<_>>();
  if x<y&&!st.iter().any(|&z|z!=0){m2.push((x,y));}
  for z2 in 0..K*K{let xx=x+K*K*(z2/K);let yy=y+K*K*(z2%K);if xx<yy&&!(0..p).any(|j|st[j]&finish[j*K*K+z2]!=0){m3.push((xx,yy));}}
 }}
 let pm=fs::read_to_string(&a[2]).unwrap().lines().filter(|l|!l.is_empty()).map(|l|{let z=l.split(',').map(|v|v.parse().unwrap()).collect::<Vec<_>>();(z[0],z[1])}).collect::<Vec<_>>();
 let pn=fs::read_to_string(&a[3]).unwrap().lines().filter(|l|!l.is_empty()).map(|l|{let z=l.split(',').map(|v|v.parse().unwrap()).collect::<Vec<_>>();(z[0],z[1])}).collect::<Vec<_>>();
 assert_eq!(m2,pm);assert_eq!(m3,pn);
 let mut perms=Vec::new();for i in 0..4{for j in 0..4{for k in 0..4{for l in 0..4{if i!=j&&i!=k&&i!=l&&j!=k&&j!=l&&k!=l{perms.push([i,j,k,l]);}}}}}
 let ap=|w:[usize;4]|{for pm in &perms{let mut y=pm.map(|i|w[i]);let mut m=START;for _ in 0..3{let z=y.iter().fold(0,|s,v|s*K+v%K);m=step(m,&quad[z*S..(z+1)*S]);if m==0{break;}for v in &mut y{*v/=K;}}if m!=0{return true;}}false};
 let mut cf=Vec::new();for i in 0..m3.len(){let(a,b)=m3[i];for j in i+1..m3.len(){let(c,d)=m3[j];if a==c||a==d||b==c||b==d{cf.push((i,j,0));}else if ap([a,b,c,d]){cf.push((i,j,1));}}}
 let ex=fs::read_to_string(&a[4]).unwrap().lines().skip(1).map(|l|{let z=l.split(',').map(|v|v.parse().unwrap()).collect::<Vec<_>>();(z[0],z[1],z[2])}).collect::<Vec<_>>();assert_eq!(cf,ex);
 println!("independent cyclic residual automaton transitions={} D2_missing={} D3_missing={} conflict_rows={} four_AP_conflicts={} exact_match_all",transitions,m2.len(),m3.len(),cf.len(),cf.iter().filter(|v|v.2==1).count());
}

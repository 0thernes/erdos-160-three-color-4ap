use std::{fs,env};
const K:usize=18;const Q:usize=127;const S:usize=24;
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect()}
fn step(mut z:u32,mat:&[u32])->u32{let mut out=0;while z!=0{let i=z.trailing_zeros()as usize;z&=z-1;out|=mat[i];}out}
fn main(){
 let a:Vec<String>=env::args().collect();let C=read(&a[1]);assert_eq!(C.len(),Q);
 let mut pts=Vec::new();for i in 0..4{for j in 0..4{if i==j{continue;}for r in 0..4{for s in r+1..4{if (i==r&&j==s)||(i==s&&j==r){continue;}pts.push((i,j,r,s));}}}}
 let P=pts.len();assert_eq!(P,60);
 let mut mats=vec![0u32;P*K*K*S];let mut transitions=0u64;
 for c1 in 0..2{for c2 in 0..3{for c3 in 0..4{
  let src=c1*12+c2*4+c3;
  for x in 0..Q{for d in 0..Q{
   let y=[x,x+d+c1,x+2*d+c2,x+3*d+c3];
   let dst=(y[1]/Q)*12+(y[2]/Q)*4+y[3]/Q;
   assert!(dst<S);let colors=std::array::from_fn::<_,4,_>(|i|C[y[i]%Q]);
   for (p,&(i,j,r,s)) in pts.iter().enumerate(){
    if colors[r]==colors[s]{let sym=colors[i]*K+colors[j];mats[(p*K*K+sym)*S+src]|=1<<dst;transitions+=1;}
   }
  }}
 }}}
 let sy=K*K;
 let mut cov=vec![[0u64;6];P*S];for p in 0..P{for z in 0..sy{for j in 0..S{if mats[(p*sy+z)*S+j]!=0{cov[p*S+j][z/64]|=1u64<<(z%64);}}}}
 let full=[u64::MAX,u64::MAX,u64::MAX,u64::MAX,u64::MAX,15u64];
 let mut order=(0..P).collect::<Vec<_>>();
 order.sort_by_key(|&p|std::cmp::Reverse((0..S).map(|j|cov[p*S+j].iter().map(|v|v.count_ones()).sum::<u32>()).max().unwrap()));
 let get=|p:usize,z:usize,m:u32|step(m,&mats[(p*sy+z)*S..(p*sy+z+1)*S]);
 let mut one=vec![0u32;sy*P];for z in 0..sy{for p in 0..P{one[z*P+p]=get(p,z,1);}}
 let mut miss=Vec::new();let mut tested=0u64;let mut pruned=0u64;
 for z0 in 0..sy{for z1 in 0..sy{
  let x=z0/K+K*(z1/K);let y=z0%K+K*(z1%K);let st=(0..P).map(|p|get(p,z1,one[z0*P+p])).collect::<Vec<_>>();
  for z2 in 0..sy{
   let xx=x+K*K*(z2/K);let yy=y+K*K*(z2%K);if xx>yy{continue;}tested+=if xx<yy{sy as u64}else{(K*(K-1)/2)as u64};
   let mut mask=[0u64;6];
   for &p in &order{
    let mut m=get(p,z2,st[p]);
    while m!=0{let j=m.trailing_zeros()as usize;m&=m-1;for k in 0..6{mask[k]|=cov[p*S+j][k];}if mask==full{break;}}
    if mask==full{break;}
   }
   if mask==full{pruned+=1;continue;}
   for k in 0..6{let mut v=full[k]&!mask[k];while v!=0{let bit=v.trailing_zeros()as usize;v&=v-1;let z=k*64+bit;if xx==yy&&z/K>=z%K{continue;}let a=xx+K*K*K*(z/K);let b=yy+K*K*K*(z%K);miss.push((a.min(b),a.max(b)));}}
  }
 }}
 let n=K.pow(4)as u64;assert_eq!(tested,n*(n-1)/2);
 miss.sort_unstable();let expect=fs::read_to_string(&a[2]).unwrap().lines().map(|l|{let z=l.split(',').map(|v|v.parse().unwrap()).collect::<Vec<_>>();(z[0],z[1])}).collect::<Vec<_>>();assert_eq!(miss,expect);
 println!("independent positive carry D4 pairs={} coverage_pruned={} missing={} exact_match",tested,pruned,miss.len());
}

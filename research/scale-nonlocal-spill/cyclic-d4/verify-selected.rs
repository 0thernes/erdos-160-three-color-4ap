use std::{fs,env};
const K:usize=18;const Q:i32=127;const S:usize=9;const START:u16=1<<4;
fn idx(a:i32,b:i32)->usize{assert!((-1..=1).contains(&a)&&(-1..=1).contains(&b));((a+1)*3+b+1)as usize}
fn step(mut z:u16,mat:&[u16])->u16{let mut out=0;while z!=0{let i=z.trailing_zeros()as usize;z&=z-1;out|=mat[i];}out}
fn main(){
 let a:Vec<String>=env::args().collect();let c=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|x|x.parse::<usize>().unwrap()).collect::<Vec<_>>();
 let mut quad=vec![0u16;K*K*K*K*S];
 for k in -1..=1{for l in -1..=1{let src=idx(k,l);for z0 in 0..Q{for z1 in 0..Q{
  let z2=(2*z1-z0-k).rem_euclid(Q);let kp=(z0-2*z1+z2+k)/Q;let z3=(2*z2-z1-l).rem_euclid(Q);let lp=(z1-2*z2+z3+l)/Q;let dst=idx(kp,lp);
  let z=[z0,z1,z2,z3].map(|x|c[x as usize]);quad[z.iter().fold(0,|u,&v|u*K+v)*S+src]|=1<<dst;
 }}}}
 let mut perms=Vec::new();for i in 0..4{for j in 0..4{for k in 0..4{for l in 0..4{if i!=j&&i!=k&&i!=l&&j!=k&&j!=l&&k!=l{perms.push([i,j,k,l]);}}}}}
 let ap=|w:[usize;4]|{for pm in &perms{let mut y=pm.map(|i|w[i]);let mut m=START;for _ in 0..4{let z=y.iter().fold(0,|s,v|s*K+v%K);m=step(m,&quad[z*S..(z+1)*S]);if m==0{break;}for v in &mut y{*v/=K;}}if m!=0{return true;}}false};
 let es=fs::read_to_string(&a[2]).unwrap().lines().map(|l|{let z=l.split(',').map(|v|v.parse().unwrap()).collect::<Vec<_>>();(z[0],z[1])}).collect::<Vec<_>>();
 let mut count=0;for i in 0..es.len(){let(a,b)=es[i];for j in i+1..es.len(){let(c,d)=es[j];assert!(a!=c&&a!=d&&b!=c&&b!=d);assert!(!ap([a,b,c,d]));count+=1;}}
 assert!(ap([5238,81765,337,40999]));assert!(ap([5238,81765,338,41000]));
 println!("independent D4 residual matching={} pairs={} all compatible, both branch conflicts verified",es.len(),count);
}

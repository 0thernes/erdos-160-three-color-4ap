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
 println!("cyclic modulo radix block: D2_missing={} D3_missing={} D2={:?} D3first={:?}",m2.len(),m3.len(),m2,&m3[..m3.len().min(20)]);
 fs::write(&a[2],m2.iter().map(|(x,y)|format!("{},{}",x,y)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
 fs::write(&a[3],m3.iter().map(|(x,y)|format!("{},{}",x,y)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
}

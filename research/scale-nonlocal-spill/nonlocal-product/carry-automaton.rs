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
 let mut end=vec![0u32;P*K*K];for p in 0..P{for z in 0..K*K{for i in 0..S{if mats[(p*K*K+z)*S+i]&1!=0{end[p*K*K+z]|=1<<i;}}}}
 let get=|p:usize,z:usize,mask:u32|step(mask,&mats[(p*K*K+z)*S..(p*K*K+z+1)*S]);
 let mut one=vec![0u32;K*K*P];for z in 0..K*K{for p in 0..P{one[z*P+p]=get(p,z,1);}}
 let mut miss2=Vec::new();let mut miss3=Vec::new();let mut count2=0u64;let mut count3=0u64;let mut tested2=0u64;let mut tested3=0u64;
 for z0 in 0..K*K{for z1 in 0..K*K{
  let (x0,y0)=(z0/K,z0%K);let(x1,y1)=(z1/K,z1%K);let x=x0+K*x1;let y=y0+K*y1;
  let st=(0..P).map(|p|get(p,z1,one[z0*P+p])).collect::<Vec<_>>();
  if x<y{tested2+=1;if !st.iter().any(|&m|m&1!=0){count2+=1;miss2.push((x,y));}}
  for z2 in 0..K*K{
   let (x2,y2)=(z2/K,z2%K);let(xx,yy)=(x+K*K*x2,y+K*K*y2);if xx>=yy{continue;}tested3+=1;
   if !(0..P).any(|p|st[p]&end[p*K*K+z2]!=0){count3+=1;if miss3.len()<100000{miss3.push((xx,yy));}}
  }
 }}
 assert_eq!(tested2,(K*K*(K*K-1)/2)as u64);let n3=K*K*K;assert_eq!(tested3,(n3*(n3-1)/2)as u64);
 println!("radix={} labels={} states={} role_patterns={} raw_transition_matches={}",Q,K,S,P,transitions);
 println!("D2_pairs={} missing={} missing_lex={:?}",tested2,count2,miss2);
 println!("D3_pairs={} missing={} first={:?}",tested3,count3,&miss3[..miss3.len().min(12)]);
 fs::write(&a[2],miss2.iter().map(|(x,y)|format!("{},{}",x,y)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
 fs::write(&a[3],miss3.iter().map(|(x,y)|format!("{},{}",x,y)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
}

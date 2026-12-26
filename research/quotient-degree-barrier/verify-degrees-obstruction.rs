use std::{env,fs,path::Path,collections::HashSet};
fn labels(c:&[usize],a:usize,d:usize)->[usize;4]{
 let mut s=[c[a],c[a+d],c[a+2*d],c[a+3*d]];s.sort_unstable();s
}
fn distinct(s:&[usize;4])->usize{1+(s[0]!=s[1]) as usize+(s[1]!=s[2]) as usize+(s[2]!=s[3]) as usize}
fn main(){
 let path=env::args().nth(1).unwrap();
 let c:Vec<usize>=fs::read_to_string(&path).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();
 let n=c.len();let k=c.iter().copied().max().unwrap()+1;
 let mut sizes=vec![0usize;k];for &x in &c{sizes[x]+=1;}let m=*sizes.iter().max().unwrap();let realized=sizes.iter().filter(|&&x|x>0).count();
 let mut mandatory=HashSet::new();let mut three=0u64;let mut four=0u64;
 let mut best=0usize;let mut best_start=0usize;
 let mut first3=HashSet::new();let mut first4=HashSet::new();
 for a in 0..n {
  let mut four_here=0usize;
  for d in 1..=(n-1-a)/3{
   let s=labels(&c,a,d);let t=distinct(&s);assert!(t>=3);
   if t==3{
    three+=1;
    for i in 0..4{for j in i+1..4{if s[i]!=s[j]{mandatory.insert((s[i],s[j]));}}}
    if a==0{
     let mut u=s.to_vec();u.dedup();first3.insert([u[0],u[1],u[2]]);
    }
   }else{four+=1;four_here+=1;if a==0{first4.insert(s);}}
  }
  if four_here>best{best=four_here;best_start=a;}
 }
 let mut deg=vec![0usize;k];for &(u,v) in &mandatory{deg[u]+=1;deg[v]+=1;}
 let g3=*deg.iter().max().unwrap();
 let mut sets=HashSet::new();for d in 1..=(n-1-best_start)/3{let s=labels(&c,best_start,d);if distinct(&s)==4{sets.insert(s);}}
 let gamma4_lower=sets.len().max(first4.len());
 assert!(first3.len()<=g3*(g3.saturating_sub(1))/2);
 assert!((first3.len()+first4.len())*3*m>=(n-1)/3);
 assert!(three<=3*(n as u64)*(m as u64));
 assert!(three+four>=(n as u64)*(n as u64)/24);
 assert!(best<=3*m*sets.len());
 if m*144<=n {assert!(144*m*gamma4_lower>=n);}
 println!("{},{},{},{},{},{},{},{},{},{},{},{}",Path::new(&path).file_name().unwrap().to_string_lossy(),n,realized,m,three,four,g3,first3.len(),first4.len(),best_start+1,best,gamma4_lower);
}

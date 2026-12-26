use std::{env,fs,collections::HashSet};
fn main(){
 let path=env::args().nth(1).unwrap();
 let c:Vec<usize>=fs::read_to_string(&path).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();
 let n=c.len();let palette=c.iter().copied().max().unwrap()+1;
 let mut three=0u64;let mut four=0u64;let mut mandatory=HashSet::new();let mut incidence=vec![0u64;palette];
 for a in 0..n {for d in 1..=(n-1-a)/3 {
  let mut s=[c[a],c[a+d],c[a+2*d],c[a+3*d]];
  s.sort_unstable();
  let unique=1+(s[0]!=s[1]) as usize+(s[1]!=s[2]) as usize+(s[2]!=s[3]) as usize;
  assert!(unique>=3);
  if unique==4 {four+=1;for i in s{incidence[i]+=1;}}
  else {three+=1;for i in 0..4 {for j in i+1..4 {if s[i]!=s[j]{mandatory.insert((s[i],s[j]));}}}}
 }}
 let mut degrees=vec![0u64;palette];for &(u,v) in &mandatory{degrees[u]+=1;degrees[v]+=1;}
 let deg3=*degrees.iter().max().unwrap();let deg4=*incidence.iter().max().unwrap();
 let x=224*deg4;let mut lo=0u64;let mut hi=x.max(1);while lo<hi{let mid=lo+(hi-lo)/2;if (mid as u128)*(mid as u128)>=x as u128{hi=mid;}else{lo=mid+1;}}let k=lo;
 let K=4u64.max(32*deg3).max(k);
 println!("{},{},{},{},{},{},{},{}",path,n,palette,three,four,deg3,deg4,K);
}

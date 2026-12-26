use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){
 let a:Vec<String>=env::args().collect();let c=read(&a[1]);let n=c.len();let p=*c.iter().max().unwrap()+1;let mut edge=vec![false;p*p];let mut n3=0u64;let mut n4=0u64;
 for d in 1..=(n-1)/3{for x in 0..n-3*d{
  let mut z=[c[x],c[x+d],c[x+2*d],c[x+3*d]];z.sort_unstable();let k=(0..4).filter(|&i|i==0||z[i]!=z[i-1]).count();assert!(k>=3);
  if k==3{n3+=1;for i in 0..4{for j in i+1..4{if z[i]!=z[j]{edge[z[i]*p+z[j]]=true;}}}}else{n4+=1;}
 }}
 let missing:Vec<_>=(0..p).flat_map(|a|(a+1..p).map(move|b|(a,b))).filter(|&(a,b)|!edge[a*p+b]).collect();
 println!("N={} palette={} AP3={} AP4={} mandatory={} possible={} missing={:?}",n,p,n3,n4,p*(p-1)/2-missing.len(),p*(p-1)/2,missing);
 assert_eq!(missing.len(),2);
 let(a0,b0)=missing[0];let(a1,b1)=missing[1];
 let disjoint=a0!=a1&&a0!=b1&&b0!=a1&&b0!=b1;
 let mut count=0u64;let mut first=None;
 if disjoint{
  for d in 1..=(n-1)/3{for x in 0..n-3*d{let z=[c[x],c[x+d],c[x+2*d],c[x+3*d]];
   if [a0,b0,a1,b1].iter().all(|v|z.contains(v)){count+=1;if first.is_none(){first=Some((x,d,z));}}
  }}
 }
 println!("disjoint={} complementary_AP_count={} first={:?}",disjoint,count,first);
 let mut m=(0..p).collect::<Vec<_>>();m[b0]=a0;if disjoint&&count==0{m[b1]=a1;}
 let mut id=std::collections::HashMap::new();let out=c.iter().map(|&v|{let next=id.len();*id.entry(m[v]).or_insert(next)}).collect::<Vec<_>>();
 for d in 1..=(n-1)/3{for x in 0..n-3*d{let z=[out[x],out[x+d],out[x+2*d],out[x+3*d]];assert!((0..4).filter(|&i|!z[..i].contains(&z[i])).count()>=3);}}
 println!("exact_optimum_palette={} witness_full_APs={}",id.len(),n3+n4);
 fs::write(&a[2],out.iter().map(|x|x.to_string()).collect::<Vec<_>>().join(" ")+"\n").unwrap();
}

use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){let a:Vec<String>=env::args().collect();let c=read(&a[1]);let n=c.len();let p=*c.iter().max().unwrap()+1;let mut cls=vec![Vec::new();p];for(i,&x)in c.iter().enumerate(){cls[x].push(i);}assert!(cls.iter().all(|x|!x.is_empty()));
let mut n3=0u64;let mut n4=0u64;let mut mandatory=vec![false;p*p];
for d in 1..=(n-1)/3{for x in 0..n-3*d{
 let mut z=[c[x],c[x+d],c[x+2*d],c[x+3*d]];
 let mut e=0;for i in 0..4{for j in i+1..4{e+=(z[i]==z[j])as usize;}}
 assert!(e<=1,"bad progression start {} step {}",x,d);
 if e==1{n3+=1;z.sort_unstable();for i in 0..4{for j in i+1..4{if z[i]!=z[j]{mandatory[z[i]*p+z[j]]=true;}}}}
 else{n4+=1;}
}}
let m=mandatory.iter().filter(|&&x|x).count();let mut pairs=0u64;let mut roles=0u64;let mut checks=0u64;
for xs in &cls {for i in 0..xs.len(){for j in i+1..xs.len(){
 pairs+=1;let x=xs[i];let y=xs[j];
 for r in 0..4{for s in r+1..4{
 roles+=1;let delta=y-x;let span=s-r;if delta%span!=0{continue;}let d=delta/span;if x<r*d{continue;}let z=x-r*d;if z+3*d>=n{continue;}
 checks+=1;let w=[c[z],c[z+d],c[z+2*d],c[z+3*d]];
 assert!((0..4).filter(|&i|!w[..i].contains(&w[i])).count()>=3);
 }}
}}}
assert_eq!(checks,n3,"each valid 3-color AP has exactly one equal pair, so role enumeration occurs exactly once");
println!("file={} N={} palette={} max_class={} AP3={} AP4={} total={} mandatory_edges={} possible_edges={} pair_count={} role_tests={} independently_valid_APs={}",a[1],n,p,cls.iter().map(Vec::len).max().unwrap(),n3,n4,n3+n4,m,p*(p-1)/2,pairs,roles,checks);
}

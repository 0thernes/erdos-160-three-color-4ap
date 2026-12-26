use std::{fs,collections::BTreeMap};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect()}
fn bad(v:[usize;4])->bool{let a=v[0];let b=v.into_iter().find(|&x|*x!=a).copied().unwrap_or(a);v.iter().all(|&x|x==a||x==b)}
fn main(){let a:Vec<_>=std::env::args().collect();let g=read(&a[1]); let old=read(&a[2]);let out=read(&a[3]);let n=g.len();assert_eq!(old.len(),n);assert_eq!(out.len(),n);let mut bads=[0u64;4];let mut count=0u64;let mut pairs=0u64;let mut groups=BTreeMap::<usize,Vec<usize>>::new();for(i,&c)in g.iter().enumerate(){groups.entry(c).or_default().push(i);}
for (c,rows) in &groups{for(i,&x) in rows.iter().enumerate(){for &y in &rows[i+1..]{pairs+=1;if (x+y)%2==0{assert_ne!(g[(x+y)/2],*c);}}}}
let mut map=BTreeMap::new();for i in 0..n{if let Some(c)=map.insert(out[i],g[i]){assert_eq!(c,g[i]);}}
for d in 1..=(n-1)/3{for x in 0..n-3*d{count+=1;let p=[x,x+d,x+2*d,x+3*d];if bad(p.map(|u|g[u])){bads[0]+=1;let key=p.map(|u|2*g[u]+usize::from(g[u]!=old[u]));if bad(key){bads[1]+=1;}}if bad(p.map(|u|old[u])){bads[2]+=1;}if bad(p.map(|u|out[u])){bads[3]+=1;}}}
assert_eq!(bads[2],0);assert_eq!(bads[3],0);println!("n={n} full_4AP={count} all_3AP_endpoint_pairs={pairs} bad_g={} bad_mark={} bad_old={} bad_refined={} realized={}",bads[0],bads[1],bads[2],bads[3],map.len());}

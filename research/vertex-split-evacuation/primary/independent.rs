use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){
 let a:Vec<String>=env::args().collect();let c=read(&a[1]);let n=c.len();let k=1+*c.iter().max().unwrap();
 let mut classes=vec![Vec::new();k];for (i,&x) in c.iter().enumerate(){classes[x].push(i);}
 assert!(classes.iter().all(|v|!v.is_empty()));
 let blocks=(k+63)/64;let mut forbidden=vec![0u64;n*blocks];
 let(mut pair_count,mut role_checks,mut equal_aps)=(0u64,0u64,0u64);
 // Each equal pair and each of the six increasing positions yields at most
 // one proper AP. Each old 3-label AP appears exactly once, no 4-label AP.
 for (dup,xs) in classes.iter().enumerate(){
  for r in 0..xs.len(){for s in r+1..xs.len(){
    pair_count+=1;let (x,y)=(xs[r],xs[s]);
    for i in 0..4{for j in i+1..4{role_checks+=1;
      if (y-x)%(j-i)!=0{continue;}let d=(y-x)/(j-i);if x<i*d{continue;}
      let st=x-i*d;if st+3*d>=n{continue;}
      let rest:Vec<usize>=(0..4).filter(|&z|z!=i&&z!=j).map(|z|st+z*d).collect();
      let(u,v)=(rest[0],rest[1]);assert!(c[u]!=dup&&c[v]!=dup&&c[u]!=c[v],"bad AP");
      equal_aps+=1;
      for (z,w) in [(u,v),(v,u)]{for target in [dup,c[w]]{forbidden[z*blocks+target/64]|=1u64<<(target%64);}}
    }}
  }}
 }
 // Independent complete start/step scan: distinct-count directly via sort.
 let(mut three,mut four)=(0u64,0u64);
 for st in 0..n {for d in 1..=(n-1-st)/3 {
   let mut x=[c[st],c[st+d],c[st+2*d],c[st+3*d]];x.sort_unstable();
   let distinct=1+(x[0]!=x[1])as u64+(x[1]!=x[2])as u64+(x[2]!=x[3])as u64;
   assert!(distinct>=3,"bad AP start {} step {}",st+1,d);
   if distinct==3{three+=1;}else{four+=1;}
 }}
 assert_eq!(three,equal_aps);
 let mut frozen=vec![0usize;k];let mut list_hist=vec![0usize;k];
 for i in 0..n{
   let count=(0..k).filter(|&z|z!=c[i]&&((forbidden[i*blocks+z/64]>>(z%64))&1)==0).count();
   list_hist[count]+=1;if count==0{frozen[c[i]]+=1;}
 }
 // Optional byte-for-byte logical list comparison to primary file.
 if a.len()>2 && a[2]!="-"{let s=fs::read_to_string(&a[2]).unwrap();let rows:Vec<&str>=s.lines().collect();assert_eq!(rows.len(),n);
    for (i,row) in rows.iter().enumerate(){let z:Vec<&str>=row.split_whitespace().collect();assert_eq!(z[0].parse::<usize>().unwrap(),i+1);assert_eq!(z[1].parse::<usize>().unwrap(),c[i]);for b in 0..blocks{assert_eq!(u64::from_str_radix(z[3+b],16).unwrap(),forbidden[i*blocks+b]);}}
 }
 println!("N={} K={} AP3={} AP4={} total={} pair_count={} role_checks={} equal_APs={} frozen_vertices={} classes_with_frozen={} all_lists_match={}",n,k,three,four,three+four,pair_count,role_checks,equal_aps,frozen.iter().sum::<usize>(),frozen.iter().filter(|&&x|x>0).count(),a.len()>2&&a[2]!="-");
}

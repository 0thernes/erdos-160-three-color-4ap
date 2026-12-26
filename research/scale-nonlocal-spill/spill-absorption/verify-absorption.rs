use std::{fs,env};
const NONE:usize=usize::MAX;
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){
 let a:Vec<String>=env::args().collect();let mut c=if a[1]=="explicit"{read(&a[2])}else{let map=read(&a[2]);let dig=read(&a[3]);let q=dig.len();let d=a[4].parse::<u32>().unwrap();let k=*dig.iter().max().unwrap()+1;(0..q.pow(d)).map(|mut x|{let mut code=0;let mut p=1;for _ in 0..d{code+=p*dig[x%q];x/=q;p*=k;}map[code]}).collect()};
 let n=c.len();let k=*c.iter().max().unwrap()+1;let n0=n as i64;let cyc=&a[a.len()-2]=="cyclic";assert!(!cyc||n%2==1);
 let mut deleted=std::collections::HashMap::new();
 for l in fs::read_to_string(&a[a.len()-4]).unwrap().lines().skip(1).filter(|l|!l.trim().is_empty()){
   let x=l.split(',').next().unwrap().parse::<usize>().unwrap();assert!(x<n);assert!(deleted.insert(x,c[x]).is_none());c[x]=NONE;
 }
 let mut cls=vec![Vec::new();k];for (i,&u) in c.iter().enumerate(){if u!=NONE{cls[u].push(i);}}
 let mut rolechecks=0u64;let mut records=0;
 for l in fs::read_to_string(&a[a.len()-3]).unwrap().lines().skip(1){
   let z=l.split(',').map(|x|x.parse::<usize>().unwrap()).collect::<Vec<_>>();assert_eq!(z.len(),3);let (x,old,b)=(z[0],z[1],z[2]);assert_eq!(deleted.remove(&x),Some(old));assert_eq!(c[x],NONE);
   for &y in &cls[b]{
    if cyc{
      // Ordered roles of x and y, solve the modular step since ?1,?2 invertible.
      for i in 0..3i64{for j in 0..3i64{if i==j{continue;}let span=j-i;let inv2=(n0+1)/2;let inv=match span{1=>1,-1=>-1,2=>inv2,-2=>-inv2,_=>unreachable!()};
       let d=((y as i64-x as i64)*inv).rem_euclid(n0);assert_ne!(d,0);let start=(x as i64-i*d).rem_euclid(n0);
       let other=(0..3).find(|&r|r!=i&&r!=j).unwrap();let w=(start+other*d).rem_euclid(n0)as usize;
       assert_ne!(w,x);assert_ne!(w,y);assert_ne!(c[w],b);rolechecks+=1;
      }}
    }else{
      let(u,v)=if x<y{(x,y)}else{(y,x)};
      for i in 0..3{for j in i+1..3{if (v-u)%(j-i)!=0{continue;}let d=(v-u)/(j-i);if u<i*d{continue;}let start=u-i*d;if start+2*d>=n{continue;}
       let r=(0..3).find(|&r|r!=i&&r!=j).unwrap();let w=start+r*d;assert_ne!(c[w],b);rolechecks+=1;
      }}
    }
   }
   c[x]=b;cls[b].push(x);records+=1;
 }
 assert!(deleted.is_empty());
 if a.last().unwrap()!="-"{assert_eq!(c,read(a.last().unwrap()));}
 let mut full=0u64;for(b,vs)in cls.iter().enumerate(){for i in 0..vs.len(){for j in i+1..vs.len(){full+=1;let x=vs[i];let y=vs[j];let sum=x+y;if cyc{let z=((sum+if sum%2!=0{n}else{0})/2)%n;assert_ne!(c[z],b);}else if sum%2==0{assert_ne!(c[sum/2],b);}}}}
 let used=cls.iter().filter(|v|!v.is_empty()).count();let max=cls.iter().map(Vec::len).max().unwrap();
 println!("independent N={} cyclic={} inserted={} local_valid_role_checks={} final_palette={} largest={} full_endpoint_pairs={} zero_mono3AP",n,cyc,records,rolechecks,used,max,full);
}

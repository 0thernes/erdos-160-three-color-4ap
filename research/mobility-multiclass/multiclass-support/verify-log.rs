use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn dest(i:usize,base:&[usize],c:&[usize],u:&[(usize,usize)])->usize{u.iter().find(|&&(t,_)|base[i]==t).map_or(c[i],|&(_,b)|b)}
fn test_pair(i:usize,j:usize,base:&[usize],c:&[usize],u:&[(usize,usize)],tested:&mut u64)->Option<(usize,usize)>{
 if i==j||c[i]==c[j]||dest(i,base,c,u)!=dest(j,base,c,u){return None;}
 let(x,y)=if i<j{(i,j)}else{(j,i)};
 for r in 0..3{for s in r+1..4{
  let gap=y-x;if gap%(s-r)!=0{continue;}let d=gap/(s-r);if x<r*d{continue;}let a=x-r*d;if a+3*d>=c.len(){continue;}*tested+=1;
  let z:[usize;4]=std::array::from_fn(|k|dest(a+k*d,base,c,u));
  let k=(0..4).filter(|&j|!z[..j].contains(&z[j])).count();if k<3{return Some((a,d));}
 }}
 None
}
fn bad(base:&[usize],c:&[usize],atoms:&[Vec<usize>],cls:&[Vec<usize>],u:&[(usize,usize)],tested:&mut u64)->Option<(usize,usize)>{
 for &(t,b) in u {for &i in &atoms[t]{
  // Old destination vertices that remain in target color.
  for &j in &cls[b]{if let Some(w)=test_pair(i,j,base,c,u,tested){return Some(w);}}
  // Changed atoms from any old class which now have the same destination.
  for &(s,d) in u{if s!=t&&d==b{for &j in &atoms[s]{if let Some(w)=test_pair(i,j,base,c,u,tested){return Some(w);}}}}
 }}
 None
}
fn apply(base:&[usize],c:&mut[usize],atoms:&[Vec<usize>],cls:&mut[Vec<usize>],ac:&mut[usize],u:&[(usize,usize)]){
 for &(t,_) in u{let a=ac[t];cls[a].retain(|&i|base[i]!=t);}
 for &(t,b) in u{for &i in &atoms[t]{c[i]=b;cls[b].push(i);}ac[t]=b;}
}
fn main(){
 let a:Vec<String>=env::args().collect();let base=read(&a[1]);let mut c=read(&a[2]);let expected=read(&a[4]);let n=c.len();assert_eq!(base.len(),n);let na=*base.iter().max().unwrap()+1;let p=*c.iter().max().unwrap()+1;
 let mut atoms=vec![Vec::new();na];let mut cls=vec![Vec::new();p];let mut ac=vec![usize::MAX;na];
 for i in 0..n{atoms[base[i]].push(i);cls[c[i]].push(i);if ac[base[i]]==usize::MAX{ac[base[i]]=c[i];}else{assert_eq!(ac[base[i]],c[i]);}}
 let mut tested=0u64;let mut sw=0u64;let mut mv=0u64;let mut both=0u64;let mut one=0u64;let mut rows=Vec::new();let mut idx=0;
 for line in fs::read_to_string(&a[3]).unwrap().lines(){let l:Vec<_>=line.split_whitespace().collect();let v:Vec<usize>=l[1..].iter().map(|x|x.parse().unwrap()).collect();
 if l[0]=="M"{let(t,b0,b)=(v[0],v[1],v[2]);assert_eq!(ac[t],b0);assert!(b!=b0&&!cls[b].is_empty());let u=[(t,b)];assert!(bad(&base,&c,&atoms,&cls,&u,&mut tested).is_none());apply(&base,&mut c,&atoms,&mut cls,&mut ac,&u);mv+=1;}
 else{assert_eq!(l[0],"S");let(t,s,a,b)=(v[0],v[1],v[2],v[3]);assert_ne!(t,s);assert_eq!(ac[t],a);assert_eq!(ac[s],b);assert_ne!(a,b);
 let f=bad(&base,&c,&atoms,&cls,&[(t,b)],&mut tested);let g=bad(&base,&c,&atoms,&cls,&[(s,a)],&mut tested);
 assert_eq!(f.is_none()as usize,v[4]);assert_eq!(g.is_none()as usize,v[5]);
 if let (Some((x,d)),Some((y,e)))=(f,g){both+=1;rows.push(format!("{},{},{},{},{},{},{},{},{}",idx,t,s,a,b,x,d,y,e));}else if f.is_some()||g.is_some(){one+=1;}
 let u=[(t,b),(s,a)];assert!(bad(&base,&c,&atoms,&cls,&u,&mut tested).is_none());apply(&base,&mut c,&atoms,&mut cls,&mut ac,&u);assert!(bad(&base,&c,&atoms,&cls,&[(t,a),(s,b)],&mut tested).is_none());sw+=1;
 }idx+=1;
 }
 let mut map=std::collections::HashMap::new();let out:Vec<usize>=c.iter().map(|v|{let k=map.len();*map.entry(*v).or_insert(k)}).collect();assert_eq!(out,expected);
 fs::write(&a[5],format!("operation,atom1,atom2,color1,color2,blocker1_start,blocker1_step,blocker2_start,blocker2_step\n{}\n",rows.join("\n"))).unwrap();
 println!("N={} initial_palette={} final_palette={} log_operations={} swaps={} moves={} both_blocked={} one_blocked={} exact_AP_role_tests={}",n,p,map.len(),idx,sw,mv,both,one,tested);
}

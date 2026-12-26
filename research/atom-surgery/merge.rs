use std::{fs,env};
fn can_merge(a:usize,b:usize,c:&[usize],cls:&[Vec<usize>])->bool{
 let n=c.len();
 for &u in &cls[a]{for &v in &cls[b]{
  let (x,y)=if u<v{(u,v)}else{(v,u)};
  for i in 0..4{for j in i+1..4{
   if (y-x)%(j-i)!=0{continue;}
   let d=(y-x)/(j-i); if x<i*d{continue;}let s=x-i*d;
   if s+3*d>=n{continue;}
   let mut z=[0usize;4]; for t in 0..4{let p=c[s+t*d]; z[t]=if p==b{a}else{p};}
   let count=(0..4).filter(|&t|!z[..t].contains(&z[t])).count();
   if count<3{return false;}
  }}
 }}
 true
}
fn main(){
 let args:Vec<String>=env::args().collect();let raw:Vec<usize>=fs::read_to_string(&args[1]).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect();
 let p=*raw.iter().max().unwrap()+1;let mut rng:u64=args[2].parse().unwrap();let mut c=raw;let mut cls=vec![Vec::new();p];for(i,&v)in c.iter().enumerate(){cls[v].push(i);}
 let mut live:Vec<usize>=(0..p).filter(|&i|!cls[i].is_empty()).collect();let orig=live.len();let mut checks=0u64;let mut merges=Vec::new();
 let mut missed=0; let mut last=orig;
 while missed<live.len()*30 && checks<5000000 {
  rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;let ia=rng as usize%live.len();
  rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;let ib=rng as usize%live.len();
  if ia==ib{continue;}
  let(a,b)=(live[ia],live[ib]);
  checks+=1;
  if can_merge(a,b,&c,&cls){
   let v=std::mem::take(&mut cls[b]); for &i in &v{c[i]=a;}cls[a].extend(v);live.swap_remove(ib);merges.push((a,b));missed=0;
   if last-live.len()>=250{println!("palette={} checks={}",live.len(),checks);last=live.len();}
  }else{missed+=1;}
 }
 // Complete deterministic terminal scan and repeat after success. No further
 // contraction possible in this terminal coloring, but no optimum claim.
 let mut terminal=0u64;
 'outer: loop{
  for a_i in 0..live.len(){for b_i in a_i+1..live.len(){
   let(a,b)=(live[a_i],live[b_i]);terminal+=1;
   if can_merge(a,b,&c,&cls){
    let v=std::mem::take(&mut cls[b]);for &i in &v{c[i]=a;}cls[a].extend(v);live.swap_remove(b_i);merges.push((a,b));continue 'outer;
   }
  }}
  break;
 }
 let mut mapped=std::collections::HashMap::new();let out:Vec<usize>=c.iter().map(|v|{let k=mapped.len();*mapped.entry(*v).or_insert(k)}).collect();
 assert_eq!(orig-live.len(),merges.len());assert_eq!(mapped.len(),live.len());
 fs::write(&args[3],out.iter().map(|v|v.to_string()).collect::<Vec<_>>().join(" ")+"\n").unwrap();
 fs::write(&args[4],merges.iter().map(|(a,b)|format!("{} {}",a,b)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
 println!("FINAL original={} palette={} merges={} random_checks={} terminal_checks={} maxclass={}",orig,live.len(),merges.len(),checks,terminal,cls.iter().map(Vec::len).max().unwrap());
}

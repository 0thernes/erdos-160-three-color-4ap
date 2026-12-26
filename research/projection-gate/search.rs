use std::{fs,env};
fn good(y:&[usize],space:&[usize])->Option<usize>{
 let mut c=y.iter().map(|&v|space.iter().map(|&w|v^w).min().unwrap()).collect::<Vec<_>>();
 let n=c.len();
 for d in 1..=(n-1)/3 {for i in 0..n-3*d{
  let a=c[i];let b=c[i+d];let e=c[i+2*d];let f=c[i+3*d];
  // At most one equal pair for a good AP.
  let n_eq=(a==b) as u32+(a==e) as u32+(a==f) as u32+(b==e) as u32+(b==f) as u32+(e==f) as u32;
  if n_eq>=2{return None;}
 }}
 c.sort_unstable();c.dedup();Some(c.len())
}
fn main(){
 let a:Vec<String>=env::args().collect();let x:Vec<usize>=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect();let n=x.len();let p=*x.iter().max().unwrap()+1;
 let mut rep=vec![usize::MAX;p];for(i,&v)in x.iter().enumerate(){if rep[v]==usize::MAX{rep[v]=i;}}
 let e:Vec<usize>=if a[2]=="id"{(0..p).collect()}else{rep};
 let y:Vec<usize>=x.iter().map(|&i|e[i]).collect();let s=usize::BITS-y.iter().max().unwrap().leading_zeros();let m=1usize<<s;
 let surv:Vec<usize>=fs::read_to_string(&a[3]).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect();let mut ok=vec![false;m];for &v in &surv{ok[v]=true;}
 let mut state=16026u64;let mut best=Vec::new();let mut best_used=p;let mut tests=0usize;let mut pass=0usize;
 for restart in 0..12{
  let mut space=vec![0];let mut basis=Vec::new();
  for rank in 1..=5{
   let mut gained=false;
   for _attempt in 0..350{
    state^=state<<13;state^=state>>7;state^=state<<17;let v=surv[(state as usize)%surv.len()];
    if !space.iter().all(|&w|ok[w^v]){continue;}
    let mut trial=space.clone();trial.extend(space.iter().map(|&w|w^v));
    tests+=1;
    if let Some(used)=good(&y,&trial){
     pass+=1; basis.push(v);space=trial;gained=true;
     if rank>best.len()||rank==best.len()&&used<best_used{best=basis.clone();best_used=used;println!("restart={} rank={} basis={:?} actual_used={} tests={} pass={}",restart,rank,best,used,tests,pass);}
     break;
    }
   }
   if !gained{break;}
  }
 }
 println!("FINAL embedding={} n={} best_rank={} basis={:?} actual_used={} tests={} passes={}",a[2],n,best.len(),best,best_used,tests,pass);
}

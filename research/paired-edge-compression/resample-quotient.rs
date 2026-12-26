use std::{env,fs,collections::{HashSet,VecDeque}};
fn rnd(s:&mut u64)->u64{*s^=*s<<13;*s^=*s>>7;*s^=*s<<17;*s}
fn bad(c:&[usize],map:&[u32],a:usize,d:usize)->bool{
 let [u,v,w,z]=[map[c[a]],map[c[a+d]],map[c[a+2*d]],map[c[a+3*d]]];
 1+(v!=u) as u32+(w!=u&&w!=v) as u32+((z!=u&&z!=v&&z!=w) as u32)<3
}
fn main(){
 let args:Vec<String>=env::args().collect();let c:Vec<usize>=fs::read_to_string(&args[1]).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();
 let k:u32=args[2].parse().unwrap();let prefix=&args[3];let n=c.len();let P=c.iter().copied().max().unwrap()+1;
 let mut seed=0x8fe73c6b1234u64;
 let mut map:Vec<u32>=(0..P).map(|_|(rnd(&mut seed)%k as u64) as u32).collect();
 let mut occ=vec![vec![];P];for (i,&x) in c.iter().enumerate(){occ[x].push(i);}
 let mut queue=VecDeque::new();for a in 0..n{for d in 1..=(n-1-a)/3{if bad(&c,&map,a,d){queue.push_back((a,d));}}}
 let initial=queue.len();let mut resampled=0usize;let mut max_queue=initial;
 while let Some((a,d))=queue.pop_front(){
  if !bad(&c,&map,a,d){continue;}
  resampled+=1;assert!(resampled<=50000,"bounded resampling budget exhausted");
  let vars:HashSet<usize>=[c[a],c[a+d],c[a+2*d],c[a+3*d]].into_iter().collect();
  // Deterministic sorted resampling, not HashSet iteration order.
  let mut vars:Vec<usize>=vars.into_iter().collect();vars.sort_unstable();
  for &x in &vars{map[x]=(rnd(&mut seed)%k as u64) as u32;}
  for &x in &vars{for &i in &occ[x]{for role in 0usize..4 {
   let left=if role>0{i/role}else{n};
   let right=if role<3{(n-1-i)/(3-role)}else{n};
   for step in 1..=left.min(right){let start=i-role*step;if bad(&c,&map,start,step){queue.push_back((start,step));}}
  }}}
  max_queue=max_queue.max(queue.len());
 }
 let out:Vec<u32>=c.iter().map(|&x|map[x]).collect();
 let actual=out.iter().copied().collect::<HashSet<_>>().len();
 let stringify=|v:&[u32]|v.iter().map(|x|x.to_string()).collect::<Vec<_>>().join(" ")+"\n";
 fs::write(format!("{}-map.txt",prefix),stringify(&map)).unwrap();
 fs::write(format!("{}-color.txt",prefix),stringify(&out)).unwrap();
 println!("N={}, input_palette={}, K={}, actual_colors={}, initial_bad={}, resampled={}, max_queue={}",n,P,k,actual,initial,resampled,max_queue);
}

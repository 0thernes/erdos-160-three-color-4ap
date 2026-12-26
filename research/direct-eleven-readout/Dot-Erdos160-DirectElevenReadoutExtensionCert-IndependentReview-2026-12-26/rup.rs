// Independent RUP verifier: immutable clauses, explicit watch positions, no clause deletion.
use std::{env,fs::File,io::{BufRead,BufReader}};
fn ix(x:i32)->usize { 2*(x.abs() as usize)+usize::from(x<0) }
struct Solver { c:Vec<Vec<i32>>, pos:Vec<[usize;2]>, buckets:Vec<Vec<usize>>, units:Vec<i32>, value:Vec<i8>, trail:Vec<i32>, contradiction:bool }
impl Solver {
 fn new(n:usize)->Self{Self{c:vec![],pos:vec![],buckets:vec![vec![];2*(n+1)],units:vec![],value:vec![0;n+1],trail:vec![],contradiction:false}}
 fn val(&self,l:i32)->i8 { self.value[l.abs() as usize]*if l<0{-1}else{1} }
 fn set(&mut self,l:i32)->bool { let v=self.val(l); if v!=0{return v>0;} self.value[l.abs() as usize]=if l>0{1}else{-1}; self.trail.push(l);true }
 fn reset(&mut self){for l in self.trail.drain(..){self.value[l.abs() as usize]=0;}}
 fn add(&mut self,mut c:Vec<i32>){c.sort();c.dedup();if c.iter().any(|x|c.binary_search(&-*x).is_ok()){return;}if c.is_empty(){self.contradiction=true;return;}if c.len()==1{self.units.push(c[0]);return;}let id=self.c.len();self.buckets[ix(c[0])].push(id);self.buckets[ix(c[1])].push(id);self.c.push(c);self.pos.push([0,1]);}
 fn rup(&mut self,c:&[i32])->bool {self.reset();if self.contradiction{return true;}for i in 0..self.units.len(){if !self.set(self.units[i]){return true;}}for &l in c{if !self.set(-l){return true;}}
  let mut head=0;while head<self.trail.len(){let bad=-self.trail[head];head+=1;let k=ix(bad);let mut j=0;while j<self.buckets[k].len(){let id=self.buckets[k][j];let w=self.pos[id];let side=if self.c[id][w[0]]==bad{0}else{assert_eq!(self.c[id][w[1]],bad);1};let other=self.c[id][w[1-side]];
   if self.val(other)>0{j+=1;continue;}let replacement=(0..self.c[id].len()).find(|&i|i!=w[0]&&i!=w[1]&&self.val(self.c[id][i])>=0);
   if let Some(i)=replacement {self.pos[id][side]=i;let l=self.c[id][i];assert_ne!(l,bad);self.buckets[k].swap_remove(j);self.buckets[ix(l)].push(id);continue;}
   // All other literals false: the clause is unit or contradictory.
   if !self.set(other){return true;}j+=1;
  }}false
 }
}
fn parse(line:&str,n:usize)->Vec<i32>{let mut c:Vec<i32>=line.split_whitespace().map(|x|x.parse().unwrap()).collect();assert_eq!(c.pop(),Some(0));assert!(c.iter().all(|&x|x!=0&&(x.abs() as usize)<=n));c}
fn main(){let args:Vec<_>=env::args().collect();let mut lines=BufReader::new(File::open(&args[1]).unwrap()).lines();let header=lines.next().unwrap().unwrap();let p:Vec<_>=header.split_whitespace().collect();assert_eq!(p.len(),4);assert_eq!(&p[..2],&["p","cnf"]);let n=p[2].parse().unwrap();let m:usize=p[3].parse().unwrap();let mut s=Solver::new(n);let mut base=0;for line in lines{let line=line.unwrap();s.add(parse(&line,n));base+=1;}assert_eq!(base,m);let mut adds=0;let mut skips=0;let mut empty=false;for line in BufReader::new(File::open(&args[2]).unwrap()).lines(){let line=line.unwrap();if line.starts_with("d "){skips+=1;continue;}let c=parse(&line,n);assert!(s.rup(&c),"non-RUP addition {}",adds+1);adds+=1;if c.is_empty(){empty=true;break;}s.reset();s.add(c);}assert!(empty);println!("PASS base={} additions={} ignored_deletions={} final_empty",base,adds,skips);}

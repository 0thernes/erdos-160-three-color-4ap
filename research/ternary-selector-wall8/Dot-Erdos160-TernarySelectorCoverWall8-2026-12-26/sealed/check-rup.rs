use std::{fs::File,io::{BufRead,BufReader}};
fn index(l:i32)->usize{2*(l.unsigned_abs() as usize-1)+usize::from(l<0)}
#[derive(Default)]struct Engine{clauses:Vec<Vec<i32>>,watch:Vec<Vec<usize>>,units:Vec<i32>,val:Vec<i8>,trail:Vec<i32>,empty:bool}
impl Engine{
fn new(n:usize)->Self{Self{watch:vec![Vec::new();2*n],val:vec![0;n+1],..Default::default()}}
fn add(&mut self,mut c:Vec<i32>){
 c.sort_unstable();c.dedup();
 if c.iter().any(|l|c.binary_search(&-*l).is_ok()){return}
 if c.is_empty(){self.empty=true;return}
 if c.len()==1{self.units.push(c[0]);return}
 let id=self.clauses.len();self.watch[index(c[0])].push(id);self.watch[index(c[1])].push(id);self.clauses.push(c)
}
fn value(&self,l:i32)->i8{self.val[l.unsigned_abs() as usize]*(if l>0{1}else{-1})}
fn assign(&mut self,l:i32)->bool{
 match self.value(l){1=>true,-1=>false,0=>{self.val[l.unsigned_abs() as usize]=if l>0{1}else{-1};self.trail.push(l);true},_=>unreachable!()}
}
fn clear(&mut self){for l in self.trail.drain(..){self.val[l.unsigned_abs()as usize]=0;}}
fn conflict(&mut self,c:&[i32])->bool{
 self.clear();if self.empty{return true}
 for l in self.units.clone(){if !self.assign(l){return true}}
 for &l in c{if !self.assign(-l){return true}}
 let mut q=0;
 while q<self.trail.len(){
  let bad=-self.trail[q];q+=1;let k=index(bad);
  let pending=std::mem::take(&mut self.watch[k]);let mut iter=pending.into_iter();
  while let Some(id)=iter.next(){
   let pos=if self.clauses[id][0]==bad{0}else if self.clauses[id][1]==bad{1}else{panic!("stale watch")};
   let other=self.clauses[id][1-pos];
   if self.value(other)==1{self.watch[k].push(id);continue}
   let replacement=(2..self.clauses[id].len()).find(|&j|self.value(self.clauses[id][j])!=-1);
   if let Some(j)=replacement{
    self.clauses[id].swap(pos,j);
    self.watch[index(self.clauses[id][pos])].push(id);
    continue
   }
   self.watch[k].push(id);
   if !self.assign(other){
    self.watch[k].extend(iter);return true
   }
  }
 }
 false
}
}
fn parse(line:&str,n:usize)->Vec<i32>{
 let mut c:Vec<i32>=line.split_whitespace().map(|x|x.parse().unwrap()).collect();
 assert_eq!(c.pop(),Some(0));assert!(c.iter().all(|&x|x!=0&&x.unsigned_abs() as usize<=n));c
}
fn main(){
 let args:Vec<_>=std::env::args().collect();let mut base=0;let mut lines=BufReader::new(File::open(&args[1]).unwrap()).lines();let head=lines.next().unwrap().unwrap();let h:Vec<_>=head.split_whitespace().collect();assert_eq!(h[0],"p");assert_eq!(h[1],"cnf");let n:usize=h[2].parse().unwrap();let expected:usize=h[3].parse().unwrap();let mut e=Engine::new(n);
 for l in lines{
  let l=l.unwrap();if l.starts_with('p')||l.starts_with('c'){continue}e.add(parse(&l,n));base+=1;
 }
 assert_eq!(base,expected);let mut adds=0;let mut dels=0;let mut empty=false;
 for (i,l) in BufReader::new(File::open(&args[2]).unwrap()).lines().enumerate(){
  let l=l.unwrap();if l.starts_with('d'){dels+=1;continue}
  let c=parse(&l,n);assert!(e.conflict(&c),"Not RUP at line {}",i+1);e.clear();adds+=1;
  if c.is_empty(){empty=true;println!("EMPTY verified at line {}: {} RUP additions, {} skipped deletions, {} base clauses",i+1,adds,dels,base);break}
  e.add(c);
  if adds%10000==0{println!("checked {}",adds)}
 }
 assert!(empty);println!("PASS independent standalone Rust watched-literal RUP checker, no SAT solver")
}


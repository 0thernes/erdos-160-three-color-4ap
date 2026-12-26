use std::io::{BufRead,BufReader};
use std::fs::File;
fn v(l:i32)->usize{l.unsigned_abs()as usize}
fn idx(l:i32)->usize{2*v(l)+usize::from(l<0)}
struct DB{n:usize,val:Vec<i8>,trail:Vec<i32>,units:Vec<i32>,cs:Vec<Vec<i32>>,watch:Vec<Vec<usize>>,empty:bool}
impl DB{
fn new(n:usize)->Self{Self{n,val:vec![0;n+1],trail:vec![],units:vec![],cs:vec![],watch:vec![vec![];2*(n+1)],empty:false}}
fn lit(&self,l:i32)->i8{self.val[v(l)]*if l>0{1}else{-1}}
fn set(&mut self,l:i32)->bool{let x=self.lit(l);if x!=0{return x==1}self.val[v(l)]=if l>0{1}else{-1};self.trail.push(l);true}
fn reset(&mut self){for &l in &self.trail{self.val[v(l)]=0}self.trail.clear()}
fn add(&mut self,mut c:Vec<i32>){c.sort_unstable();c.dedup();if c.iter().any(|&l|c.binary_search(&-l).is_ok()){return}if c.is_empty(){self.empty=true;return}if c.len()==1{self.units.push(c[0]);return}let id=self.cs.len();self.watch[idx(c[0])].push(id);self.watch[idx(c[1])].push(id);self.cs.push(c)}
fn rup(&mut self,c:&[i32])->bool{self.reset();if self.empty{return true}for i in 0..self.units.len(){let l=self.units[i];if !self.set(l){return true}}for &l in c{if !self.set(-l){return true}}
let mut q=0;while q<self.trail.len(){let dead=-self.trail[q];q+=1;let k=idx(dead);let mut i=0;
while i<self.watch[k].len(){let id=self.watch[k][i];assert!(self.cs[id][0]==dead||self.cs[id][1]==dead);if self.cs[id][0]==dead{self.cs[id].swap(0,1)}let other=self.cs[id][0];if self.lit(other)==1{i+=1;continue}let mut jnew=None;for j in 2..self.cs[id].len(){if self.lit(self.cs[id][j])>=0{jnew=Some(j);break}}
if let Some(j)=jnew{self.cs[id].swap(1,j);let l=self.cs[id][1];self.watch[k].swap_remove(i);self.watch[idx(l)].push(id)}else{if !self.set(other){return true}i+=1}
}} false}
fn parse(&self,s:&str)->Vec<i32>{let mut ls:Vec<i32>=s.split_whitespace().map(|x|x.parse().unwrap()).collect();assert_eq!(ls.pop(),Some(0));assert!(ls.iter().all(|&x|x!=0&&v(x)<=self.n));ls}
}
fn main(){let args:Vec<_>=std::env::args().collect();let mut lines=BufReader::new(File::open(&args[1]).unwrap()).lines();let head=lines.next().unwrap().unwrap();let h:Vec<_>=head.split_whitespace().collect();assert_eq!(&h[..2],["p","cnf"]);let n=h[2].parse().unwrap();let expected:usize=h[3].parse().unwrap();let mut db=DB::new(n);let mut base=0;
for line in lines{let l=line.unwrap();let s=l.trim();if s.is_empty()||s.starts_with('c'){continue}let c=db.parse(s);db.add(c);base+=1}assert_eq!(base,expected);
let mut adds=0;let mut dels=0;let mut empty=None;
for(i,line)in BufReader::new(File::open(&args[2]).unwrap()).lines().enumerate(){let l=line.unwrap();let s=l.trim();if s.is_empty(){continue}if s.starts_with("d "){let _=db.parse(&s[2..]);dels+=1;continue}assert!(empty.is_none());let c=db.parse(s);assert!(db.rup(&c),"RUP rejection at line {}",i+1);adds+=1;if c.is_empty(){empty=Some(i+1)}db.add(c)}
println!("EMPTY {} additions {} deletions {} base {}",empty.expect("Missing empty"),adds,dels,base)
}

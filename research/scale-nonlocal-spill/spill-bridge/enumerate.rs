use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){
 let a:Vec<String>=env::args().collect();
 let (c,active)=if a[1]=="explicit"{let c=read(&a[2]);let p=*c.iter().max().unwrap()+1;(c,vec![true;p])}
 else{
  let map=read(&a[2]);let digit=read(&a[3]);let q=digit.len();let d=a[4].parse::<u32>().unwrap();let p=*map.iter().max().unwrap()+1;
  let k=*digit.iter().max().unwrap()+1;assert_eq!(map.len(),k.pow(d));
  let n=q.pow(d);let mut mult=vec![0usize;p];for &m in &map{mult[m]+=1;}
  let c=(0..n).map(|mut v|{let mut code=0;let mut base=1;for _ in 0..d{code+=base*digit[v%q];v/=q;base*=k;}map[code]}).collect::<Vec<_>>();
  (c,mult.iter().map(|&m|m>1).collect())
 };
 let n=c.len();let p=active.len();assert_eq!(*c.iter().max().unwrap()+1,p);
 let mut cls=vec![Vec::new();p];for (i,&x) in c.iter().enumerate(){cls[x].push(i);}
 let mut pairs=0u64;let mut skipped=0u64;let mut counts=vec![0usize;p];let mut edges=Vec::new();let mut ext=0u64;
 for (col,vs) in cls.iter().enumerate(){
  if !active[col]{skipped+=(vs.len()*(vs.len()-1)/2)as u64;continue;}
  for i in 0..vs.len(){for j in i+1..vs.len(){
    pairs+=1;let x=vs[i];let z=vs[j];if (x+z)%2!=0{continue;}let y=(x+z)/2;
    if c[y]!=col{continue;}let d=y-x;counts[col]+=1;
    if x>=d||x+3*d<n{ext+=1;}
    assert!(x<d&&x+3*d>=n);assert!(3*x<n-1&&3*y>=n&&3*y<2*(n-1)&&3*z>=2*n);
    edges.push(format!("{},{},{},{}",col,x,y,z));
  }}
 }
 let out=a.last().unwrap();fs::write(out,format!("color,x,y,z\n{}\n",edges.join("\n"))).unwrap();
 println!("N={} palette={} active_classes={} classes_with_triples={} total_triples={} max_triples_per_color={} tested_endpoint_pairs={} skipped_original_cyclic_safe_pairs={} extendible={} maxclass={}",n,p,active.iter().filter(|&&x|x).count(),counts.iter().filter(|&&x|x>0).count(),edges.len(),counts.iter().max().unwrap(),pairs,skipped,ext,cls.iter().map(Vec::len).max().unwrap());
}

use std::{fs,env};
const NONE:usize=usize::MAX;
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn safe(x:usize,b:usize,c:&[usize],cls:&[Vec<usize>],cyclic:bool)->bool{
 let n=c.len() as i64;let x=x as i64;
 for &y in &cls[b]{let y=y as i64;
  if cyclic{
   let z1=(2*x-y).rem_euclid(n)as usize;let z2=(2*y-x).rem_euclid(n)as usize;let sum=x+y;
   let z3=((sum+if sum%2!=0{n}else{0})/2).rem_euclid(n)as usize;
   if c[z1]==b||c[z2]==b||c[z3]==b{return false;}
  }else{
   let z1=2*x-y;let z2=2*y-x;
   if (z1>=0&&z1<n&&c[z1 as usize]==b)||(z2>=0&&z2<n&&c[z2 as usize]==b)||((x+y)%2==0&&c[((x+y)/2)as usize]==b){return false;}
  }
 }
 true
}
fn main(){
 let a:Vec<String>=env::args().collect();let mut c=if a[1]=="explicit"{read(&a[2])}else{let map=read(&a[2]);let dig=read(&a[3]);let q=dig.len();let d=a[4].parse::<u32>().unwrap();let k=*dig.iter().max().unwrap()+1;
 (0..q.pow(d)).map(|mut x|{let mut code=0;let mut p=1;for _ in 0..d{code+=p*dig[x%q];x/=q;p*=k;}map[code]}).collect()};
 let n=c.len();let k=*c.iter().max().unwrap()+1;let cyclic=&a[a.len()-3]=="cyclic";assert!(!cyclic||n%2==1);
 let mut spill=Vec::new();for l in fs::read_to_string(&a[a.len()-4]).unwrap().lines().skip(1).filter(|l|!l.trim().is_empty()){
 let x=l.split(',').next().unwrap().parse::<usize>().unwrap();assert!(x<n&&c[x]!=NONE);spill.push((x,c[x]));c[x]=NONE;}
 spill.sort_unstable();let mut cls=vec![Vec::new();k];for(i,&x)in c.iter().enumerate(){if x!=NONE{cls[x].push(i);}}
 let mut count=0u64;let mut log=Vec::new();let mut maxsize=0;
 for (x,old) in spill{
  let mut order=(0..k).collect::<Vec<_>>();order.sort_by_key(|&b|cls[b].len());
  let b=order.into_iter().find(|&b|{count+=1;safe(x,b,&c,&cls,cyclic)}).expect("no available existing class");
  assert!(c[x]==NONE);c[x]=b;cls[b].push(x);maxsize=maxsize.max(cls[b].len());log.push(format!("{},{},{}",x,old,b));
 }
 let mut pairs=0u64;for (b,vs) in cls.iter().enumerate(){for i in 0..vs.len(){for j in i+1..vs.len(){pairs+=1;let x=vs[i];let y=vs[j];let sum=x+y;
  if cyclic{let z=((sum+if sum%2!=0{n}else{0})/2)%n;assert_ne!(c[z],b);}
  else if sum%2==0{assert_ne!(c[sum/2],b);}
 }}}
 let used=cls.iter().filter(|x|!x.is_empty()).count();let largest=cls.iter().map(Vec::len).max().unwrap();
 fs::write(&a[a.len()-2],format!("vertex,old_color,new_color\n{}\n",log.join("\n"))).unwrap();
 let output=a.last().unwrap();if output!="-"{fs::write(output,c.iter().map(|v|v.to_string()).collect::<Vec<_>>().join(" ")+"\n").unwrap();}
 println!("N={} cyclic={} source_palette={} final_3AP_palette={} absorbed={} target_checks={} endpoint_pairs={} largest={} max_inserted_class={} zero_mono3AP",n,cyclic,k,used,log.len(),count,pairs,largest,maxsize);
}

use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){
 let a:Vec<String>=env::args().collect();let mut c=if a[1]=="explicit"{read(&a[2])}else{let map=read(&a[2]);let dig=read(&a[3]);let q=dig.len();let d=a[4].parse::<u32>().unwrap();let k=*dig.iter().max().unwrap()+1;
 (0..q.pow(d)).map(|mut x|{let mut code=0;let mut p=1;for _ in 0..d{code+=p*dig[x%q];x/=q;p*=k;}map[code]}).collect()};
 let n=c.len();let k=*c.iter().max().unwrap()+1;let spill=&a[a.len()-2];let mut seen=vec![false;n];let mut count=0;
 for l in fs::read_to_string(spill).unwrap().lines().skip(1).filter(|l|!l.trim().is_empty()){let x=l.split(',').map(|s|s.parse::<usize>().unwrap()).collect::<Vec<_>>();
 assert_eq!(x.len(),2);assert!(x[0]<n&&!seen[x[0]]);seen[x[0]]=true;c[x[0]]=k+x[1];count+=1;}
 let p=*c.iter().max().unwrap()+1;let mut cls=vec![Vec::new();p];for(i,&x)in c.iter().enumerate(){cls[x].push(i);}
 let mut pairs=0u64;let mut bad=0u64;
 for (col,vs) in cls.iter().enumerate(){for i in 0..vs.len(){for j in i+1..vs.len(){pairs+=1;let a=vs[i];let b=vs[j];if c[((a+b+if (a+b)%2!=0{n}else{0})/2)%n]==col{bad+=1;}}}}
 assert_eq!(bad,0);
 let used=cls.iter().filter(|v|!v.is_empty()).count();let max=cls.iter().map(Vec::len).max().unwrap();
 println!("N={} source_palette={} deleted={} actual_cyclic_3AP_palette={} extra={} max_class={} endpoint_pairs={} mono_modular3AP={}",n,k,count,used,used-k,max,pairs,bad);
 let out=a.last().unwrap();if out!="-"{let mut id=std::collections::HashMap::new();let z=c.iter().map(|x|{let k=id.len();*id.entry(x).or_insert(k)}).collect::<Vec<_>>();fs::write(out,z.iter().map(|i|i.to_string()).collect::<Vec<_>>().join(" ")+"\n").unwrap();}
}



use std::{fs,env};
fn main(){
 let a:Vec<String>=env::args().collect(); let x:Vec<usize>=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect(); let n=x.len();
 let p=*x.iter().max().unwrap()+1;
 let mut rep=vec![usize::MAX;p];for(i,&v)in x.iter().enumerate(){if rep[v]==usize::MAX{rep[v]=i;}}
 assert!(rep.iter().all(|&r|r!=usize::MAX));
 let e:Vec<usize>=if a[2]=="id"{(0..p).collect()}else{rep};
 let y:Vec<usize>=x.iter().map(|&i|e[i]).collect();let s=usize::BITS-y.iter().max().unwrap().leading_zeros(); let m=1usize<<s;
 let mut forbidden=vec![false;m];let mut n3=0u64;let mut n4=0u64;
 for d in 1..=(n-1)/3 {
  for i in 0..n-3*d{
   let z=[y[i],y[i+d],y[i+2*d],y[i+3*d]];
   let mut count=0;
   for j in 0..4{ if !z[..j].contains(&z[j]){count+=1;} }
   if count==3{n3+=1;for j in 0..4{for k in j+1..4{if z[j]!=z[k]{forbidden[z[j]^z[k]]=true;}}}}
   else if count==4{n4+=1; if z[0]^z[1]^z[2]^z[3]==0{forbidden[z[0]^z[1]]=true;forbidden[z[0]^z[2]]=true;forbidden[z[0]^z[3]]=true;}}
   else{panic!("bad original {} {}",i,d);}
  }
 }
 let rem:Vec<usize>=(1..m).filter(|&j|!forbidden[j]).collect();
 println!("embedding={} n={} rank={} original_palette={} AP3={} AP4={} forbidden1={} nonzero_remaining={}",a[2],n,s,p,n3,n4,m-1-rem.len(),rem.len());
 // Exact rank one witness if at least one surviving nonzero kernel.
 if !rem.is_empty(){
 let v=rem[0];let lead=usize::BITS-1-v.leading_zeros();let c:Vec<usize>=y.iter().map(|&u|if ((u>>lead)&1)!=0 {u^v}else{u}).collect();
 let mut distinct=c.clone();distinct.sort_unstable();distinct.dedup();
 for d in 1..=(n-1)/3{for i in 0..n-3*d{let z=[c[i],c[i+d],c[i+2*d],c[i+3*d]];let count=(0..4).filter(|&j|!z[..j].contains(&z[j])).count();assert!(count>=3);}}
 println!("kernel_vector={} quotient_used={} verified_all",v,distinct.len());
 }
 // record all survivors for candidate two-dimensional kernel checks
 fs::write(&a[3],rem.iter().map(|v|v.to_string()).collect::<Vec<_>>().join(" ")+"\n").unwrap();
}

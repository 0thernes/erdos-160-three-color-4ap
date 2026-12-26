use std::fs;
fn main(){
 let args:Vec<String>=std::env::args().collect();
 let c:Vec<usize>=fs::read_to_string(&args[1]).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect();
 let n=c.len();let k=1+*c.iter().max().unwrap();let blocks=(k+63)/64;
 let mut f=vec![0u64;n*blocks];let mut ap=0u64;let mut triple=0u64;
 for d in 1..=(n-1)/3 {for a in 0..n-3*d {
   let p=[a,a+d,a+2*d,a+3*d];let x=[c[p[0]],c[p[1]],c[p[2]],c[p[3]]];ap+=1;
   let mut eq=None;for i in 0..4{for j in (i+1)..4{if x[i]==x[j]{assert!(eq.is_none(),"bad AP");eq=Some((i,j));}}}
   if let Some((i,j))=eq{
      triple+=1;let rest:Vec<usize>=(0..4).filter(|&z|z!=i&&z!=j).collect();
      let (u,v)=(rest[0],rest[1]);
      for (a,b) in [(u,v),(v,u)] {
       for target in [x[i],x[b]] {f[p[a]*blocks+target/64]|=1u64<<(target%64);}
      }
   }
 }}
 let mut frozen=vec![0usize;k];let mut sizes=vec![0usize;k];let mut m=vec![usize::MAX;k];let mut max=vec![0usize;k];
 let mut hist=vec![0usize;k];let mut lists=String::new();
 for i in 0..n{
    let mut count=0;
    for target in 0..k {if target!=c[i]&&((f[i*blocks+target/64]>>(target%64))&1)==0{count+=1;}}
    sizes[c[i]]+=1;hist[count]+=1;if count==0{frozen[c[i]]+=1;}
    m[c[i]]=m[c[i]].min(count);max[c[i]]=max[c[i]].max(count);
    lists.push_str(&format!("{} {} {}",i+1,c[i],count)); for z in 0..blocks{lists.push_str(&format!(" {:016x}",f[i*blocks+z]));}lists.push('\n');
 }
 fs::write(&args[2],lists).unwrap();
 println!("n={} colors={} allAP={} three-labelAP={}",n,k,ap,triple);
 println!("class,size,frozen,min_list,max_list");for x in 0..k{println!("{},{},{},{},{}",x,sizes[x],frozen[x],m[x],max[x]);}
 println!("hist {:?}",hist);println!("classes with no frozen {:?}",(0..k).filter(|&x|frozen[x]==0).collect::<Vec<_>>());
}

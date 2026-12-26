use std::{env,fs};
fn set(mask:&mut[u64],blocks:usize,u:usize,v:usize) {
    mask[u*blocks+v/64] |= 1u64<<(v%64);
}
fn mark(mask:&mut[u64],blocks:usize,pts:[usize;4],c:&[u16],r:usize,s:usize){
  let mut other=[0usize;2];let mut k=0;
  for j in 0..4 {if j!=r&&j!=s{other[k]=j;k+=1;}}
  let a=pts[other[0]];let b=pts[other[1]];let dup=c[pts[r]] as usize;
  assert!(c[a] as usize!=dup&&c[b] as usize!=dup&&c[a]!=c[b]);
  set(mask,blocks,a,dup);set(mask,blocks,a,c[b] as usize);
  set(mask,blocks,b,dup);set(mask,blocks,b,c[a] as usize);
}
fn main(){
 let path=env::args().nth(1).unwrap();
 let c:Vec<u16>=fs::read_to_string(path).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();
 let n=c.len();let k=*c.iter().max().unwrap() as usize+1;let blocks=(k+63)/64;
 let mut m=vec![0u64;n*blocks];let mut alt=vec![0u64;n*blocks];
 let roles=[(0usize,1usize),(0,2),(0,3),(1,2),(1,3),(2,3)];
 let(mut ap3,mut ap4)=(0u64,0u64);
 // Difference-first ordinary AP scan; no sort or equal-pair enumerator involved.
 for d in 1..=(n-1)/3 {
  let len=n-3*d;
  let(a,b,e,f)=(&c[..len],&c[d..d+len],&c[2*d..2*d+len],&c[3*d..]);
  for i in 0..len {
   let (v,w,x,y)=(a[i],b[i],e[i],f[i]);
   let bits=(v==w)as u8|((v==x)as u8)<<1|((v==y)as u8)<<2|((w==x)as u8)<<3|((w==y)as u8)<<4|((x==y)as u8)<<5;
   if bits==0{ap4+=1;continue}
   assert!(bits.is_power_of_two(),"AP with <3 colors: {} {}",i+1,d);
   let(r,s)=roles[bits.trailing_zeros()as usize];
   mark(&mut m,blocks,[i,i+d,i+2*d,i+3*d],&c,r,s);ap3+=1;
  }
 }
 // Alternative enumerate role spacing h then all equal pairs, derive forced start.
 let mut groups=vec![Vec::new();k];for(i,&v)in c.iter().enumerate(){groups[v as usize].push(i);}
 let mut pair=0u64;let mut ap=0u64;
 for g in &groups {for (i,&a) in g.iter().enumerate(){for &b in &g[i+1..]{
  pair+=1;
  for h in 1..4{if (b-a)%h!=0{continue}let d=(b-a)/h;
   for r in 0..4-h {
    if r*d>a{continue}let z=a-r*d;
    if z+3*d>=n{continue}
    mark(&mut alt,blocks,[z,z+d,z+2*d,z+3*d],&c,r,r+h);ap+=1;
   }
  }
 }}}
 assert_eq!(ap,ap3);assert_eq!(m,alt);
 let mut frozen=vec![0usize;k];
 for i in 0..n {if (0..k).all(|t|t==c[i] as usize||((m[i*blocks+t/64]>>(t%64))&1)!=0){frozen[c[i]as usize]+=1}}
 // Print actual mask checksum by stable simple rolling structure (not cryptographic).
 let mut sum=0u64;for x in m{sum=sum.rotate_left(3)^x}
 println!("N={} K={} AP3={} AP4={} total={} pair_count={} role_checks={} equal_APs={} frozen_vertices={} classes_with_frozen={} mask_fingerprint={:016x}",n,k,ap3,ap4,ap3+ap4,pair,6*pair,ap,frozen.iter().sum::<usize>(),frozen.iter().filter(|&&x|x!=0).count(),sum);
}
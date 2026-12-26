use std::{env,fs};
fn color(a:(usize,usize),s:usize)->usize { ((a.0&s).count_ones() as usize&1)+2*((a.1&s).count_ones() as usize&1) }
fn main(){
 let csv=fs::read_to_string(env::args().nth(1).unwrap()).unwrap();let mut a=[(0,0);2048];
 for row in csv.lines().skip(1){let v:Vec<usize>=row.split(',').map(|x|x.parse().unwrap()).collect();a[v[0]]=(v[1],v[2]);}
 // Alternate affine paired-digit expression; B=11 places the complement in upper digit.
 let mut weights=[0i128;11];let mut p=1i128;let mut common=0i128;
 for i in 0..11 {weights[i]=-10*p;common+=33*p;p*=121;}
 let mut val=vec![0i128;2048*2048];
 for b in 0..2048usize{for s in 0..2048usize{ let mut z=common;for i in 0..11{let bit=(b>>i)&1;let sign=(s>>i)&1; z += weights[i]*(1-bit+(1+2*bit)*sign) as i128;}val[b*2048+s]=z;}}
 // enumerate comparable masks by all ordered endpoints (not submask iteration).
 let mut count=0u64;let mut edges=0u64;
 for b in 0..2048usize{for t in b+1..2048usize{if b&t!=b{continue}let w=t^b; edges+=1;
  assert_ne!(t.count_ones(),b.count_ones());
  for s in 0..2048usize {let e=s^w;let x=val[t*2048+s];let y=val[b*2048+s];let z=val[b*2048+e];let u=val[t*2048+e];
   assert!(x!=y && x+z==2*y && y+u==2*z);
   assert!(color(a[b],s)!=color(a[b],e)||color(a[t],s)!=color(a[t],e));count+=1;
  }
 }}
 assert_eq!(edges,175099);assert_eq!(count,358602752);println!("PASS {} actual affine-encoded ordered integer APs from {} comparable pairs; zero failures",count,edges);
}

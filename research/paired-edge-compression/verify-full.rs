use std::{env,fs};
fn main(){
  let path=env::args().nth(1).unwrap();
  let c:Vec<u32>=fs::read_to_string(path).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();
  let n=c.len();
  let mut count=0u64;
  for a in 0..n {
    for d in 1..=(n-1-a)/3 {
      let [u,v,w,z]=[c[a],c[a+d],c[a+2*d],c[a+3*d]];
      let mut count_colors=1;
      count_colors+=(v!=u) as u32;
      count_colors+=(w!=u&&w!=v) as u32;
      count_colors+=(z!=u&&z!=v&&z!=w) as u32;
      assert!(count_colors>=3,"bad AP a={} d={}",a,d);
      count+=1;
    }
  }
  println!("N={}; every proper 4AP checked={}",n,count);
}

use std::{fs,env};
const K:usize=18;const Q:usize=127;const S:usize=24;
fn step(mut z:u32,mat:&[u32])->u32{let mut out=0;while z!=0{let i=z.trailing_zeros()as usize;z&=z-1;out|=mat[i];}out}
fn main(){
 let a:Vec<String>=env::args().collect();let c:Vec<usize>=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();assert_eq!(c.len(),Q);
 let es:Vec<(usize,usize)>=fs::read_to_string(&a[2]).unwrap().lines().map(|l|{let z=l.split(',').map(|v|v.parse().unwrap()).collect::<Vec<_>>();(z[0],z[1])}).collect();
 let D:usize=a[3].parse().unwrap();let mut mats=vec![0u32;K*K*K*K*S];let mut raw=0u64;
 for c1 in 0..2{for c2 in 0..3{for c3 in 0..4{let src=c1*12+c2*4+c3;
  for x in 0..Q{for d in 0..Q{let y=[x,x+d+c1,x+2*d+c2,x+3*d+c3];let dst=(y[1]/Q)*12+(y[2]/Q)*4+y[3]/Q;
   let z=y.iter().fold(0,|s,&v|s*K+c[v%Q]);mats[z*S+src]|=1<<dst;raw+=1;
  }}
 }}}
 let mut perms=Vec::new();for i in 0..4{for j in 0..4{for k in 0..4{for l in 0..4{if i!=j&&i!=k&&i!=l&&j!=k&&j!=l&&k!=l{perms.push([i,j,k,l]);}}}}}
 assert_eq!(perms.len(),24);
 let has_ap=|w:[usize;4]|{
  for perm in &perms{
   let mut y=perm.map(|i|w[i]);let mut mask=1;
   for _ in 0..D{let z=y.iter().fold(0,|s,v|s*K+v%K);mask=step(mask,&mats[z*S..(z+1)*S]);if mask==0{break;}for v in &mut y{*v/=K;}}
   if mask!=0{return true;}
  }
  false
 };
 let mut conflicts=Vec::new();let mut share=0u64;let mut ap=0u64;let mut disjoint_unconf=0u64;
 for i in 0..es.len(){let(a,b)=es[i];for j in i+1..es.len(){let(c,d)=es[j];
 if a==c||a==d||b==c||b==d{share+=1;conflicts.push((i,j,0));}
 else if has_ap([a,b,c,d]){ap+=1;conflicts.push((i,j,1));}
 else{disjoint_unconf+=1;}
 }}
 println!("D={} candidates={} raw_digit_transitions={} shared_endpoint={} four_AP_conflicts={} disjoint_compatible={} total={}",D,es.len(),raw,share,ap,disjoint_unconf,share+ap+disjoint_unconf);
 fs::write(&a[4],format!("i,j,kind\n{}\n",conflicts.iter().map(|(i,j,k)|format!("{},{},{}",i,j,k)).collect::<Vec<_>>().join("\n"))).unwrap();
}


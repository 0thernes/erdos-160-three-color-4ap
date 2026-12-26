use std::{fs,env};
const K:usize=18;const Q:i32=127;const S:usize=9;const START:u16=1<<4;
fn idx(a:i32,b:i32)->usize{assert!((-1..=1).contains(&a)&&(-1..=1).contains(&b));((a+1)*3+b+1)as usize}
fn step(mut z:u16,mat:&[u16])->u16{let mut out=0;while z!=0{let i=z.trailing_zeros()as usize;z&=z-1;out|=mat[i];}out}
fn main(){
 let a:Vec<String>=env::args().collect();let c=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|x|x.parse::<usize>().unwrap()).collect::<Vec<_>>();
 let mut pats=Vec::new();for i in 0..4{for j in 0..4{for r in 0..4{for s in r+1..4{if i!=j&&!((i==r&&j==s)||(i==s&&j==r)){pats.push((i,j,r,s));}}}}}let p=pats.len();assert_eq!(p,60);
 let mut pair=vec![0u16;p*K*K*S];let mut quad=vec![0u16;K*K*K*K*S];let mut transitions=0u64;
 for k in -1..=1{for l in -1..=1{let src=idx(k,l);
  for z0 in 0..Q{for z1 in 0..Q{
   let z2=(2*z1-z0-k).rem_euclid(Q);let kp=(z0-2*z1+z2+k)/Q;
   let z3=(2*z2-z1-l).rem_euclid(Q);let lp=(z1-2*z2+z3+l)/Q;
   assert_eq!((z0-2*z1+z2+k)%Q,0);assert_eq!((z1-2*z2+z3+l)%Q,0);let dst=idx(kp,lp);
   let z=[z0,z1,z2,z3].map(|x|c[x as usize]);let key=z.iter().fold(0,|u,&v|u*K+v);
   quad[key*S+src]|=1<<dst;transitions+=1;
   for (j,&(i0,i1,r,s)) in pats.iter().enumerate(){if z[r]==z[s]{let key=z[i0]*K+z[i1];pair[(j*K*K+key)*S+src]|=1<<dst;}}
  }}
 }}
 let sy=K*K;let mut next=vec![0u16;p*sy*512];
 let mut cov=vec![[0u64;6];p*512];
 for j in 0..p{for z in 0..sy{
  let mat=&pair[(j*sy+z)*S..(j*sy+z+1)*S];
  for m in 1..512usize{let v=step(m as u16,mat);next[(j*sy+z)*512+m]=v;if v!=0{cov[j*512+m][z/64]|=1u64<<(z%64);}}
 }}
 let full=[u64::MAX,u64::MAX,u64::MAX,u64::MAX,u64::MAX,15u64];
 let mut order=(0..p).collect::<Vec<_>>();order.sort_by_key(|&j|std::cmp::Reverse((1..512).filter(|&m|cov[j*512+m]==full).count()));
 let get=|j:usize,z:usize,m:u16|next[(j*sy+z)*512+m as usize];
 let mut one=vec![0u16;sy*p];for z in 0..sy{for j in 0..p{one[z*p+j]=get(j,z,START);}}
 let mut misses=Vec::new();let mut count=0u64;let mut prefixes=0u64;let mut tested=0u64;let mut skipped=0u64;
 for z0 in 0..sy{for z1 in 0..sy{
  let x=z0/K+K*(z1/K);let y=z0%K+K*(z1%K);
  let st=(0..p).map(|j|get(j,z1,one[z0*p+j])).collect::<Vec<_>>();
  for z2 in 0..sy{
   let xx=x+K*K*(z2/K);let yy=y+K*K*(z2%K);if xx>yy{continue;}prefixes+=1;
   tested+=if xx<yy{sy as u64}else{(K*(K-1)/2)as u64};
   let mut mask=[0u64;6];
   for &j in &order{
    let m=get(j,z2,st[j])as usize;
    let z=cov[j*512+m];
    for k in 0..6{mask[k]|=z[k];}
    if mask==full{break;}
   }
   if mask==full{skipped+=1;continue;}
   for k in 0..6{
    let mut v=full[k]&!mask[k];
    while v!=0{let bit=v.trailing_zeros()as usize;v&=v-1;let z3=k*64+bit;
     if xx==yy&&z3/K>=z3%K{continue;}
     let a=xx+K*K*K*(z3/K);let b=yy+K*K*K*(z3%K);assert_ne!(a,b);count+=1;
     if misses.len()<1000000{misses.push((a.min(b),a.max(b)));}
    }
   }
  }
 }}
 let n=K.pow(4)as u64;assert_eq!(tested,n*(n-1)/2);
 println!("D4 cyclic exact pairs={} prefixes={} full_coverage_pruned={} missing={} stored={}",tested,prefixes,skipped,count,misses.len());
 misses.sort_unstable();misses.dedup();assert_eq!(misses.len()as u64,count.min(1000000));
 fs::write(&a[2],misses.iter().map(|(x,y)|format!("{},{}",x,y)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
}

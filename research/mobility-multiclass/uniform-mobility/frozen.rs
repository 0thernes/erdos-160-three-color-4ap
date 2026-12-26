use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){
 let a:Vec<String>=env::args().collect();let base=read(&a[1]);let c=read(&a[2]);assert_eq!(base.len(),c.len());let n=c.len();let p=*c.iter().max().unwrap()+1;let na=*base.iter().max().unwrap()+1;let words=(p+63)/64;let mut f=vec![0u64;na*words];let mut ac=vec![usize::MAX;na];let mut w=vec![0;na];
 for i in 0..n{let (t,k)=(base[i],c[i]);if ac[t]==usize::MAX{ac[t]=k;}else{assert_eq!(ac[t],k);}w[t]+=1;}
 let mut ap3=0u64;let mut ap4=0u64;
 for d in 1..=(n-1)/3{for i in 0..n-3*d{
  let z=[c[i],c[i+d],c[i+2*d],c[i+3*d]];let t=[base[i],base[i+d],base[i+2*d],base[i+3*d]];
  let mut rep=None;let mut eq=0;for j in 0..4{for k in j+1..4{if z[j]==z[k]{eq+=1;rep=Some((j,k));}}}assert!(eq<=1);
  if let Some((j,k))=rep{ap3+=1;
   // For each distinct source atom touching AP, F includes both outside colors iff
   // that atom covers all positions of its current color in AP.
   for h in 0..4{if t[..h].contains(&t[h]){continue;}if (h==j||h==k)&&t[j]!=t[k]{continue;}
    for r in 0..4{if z[r]!=z[h]{f[t[h]*words+z[r]/64]|=1u64<<(z[r]%64);}}
   }
  }else{ap4+=1;}
 }}
 let mut hist=vec![0usize;p];let mut frozen_by_c=vec![0usize;p];let mut atoms_by_c=vec![0usize;p];let mut first=vec![usize::MAX;p];let mut frozen_vertices=0;let mut max=0;let mut frozen_example=None;
 for t in 0..na{assert_ne!(ac[t],usize::MAX);assert_eq!(f[t*words+ac[t]/64]>>(ac[t]%64)&1,0);let cnt=f[t*words..(t+1)*words].iter().map(|z|z.count_ones()as usize).sum::<usize>();
 hist[cnt]+=1;atoms_by_c[ac[t]]+=1;max=max.max(cnt);
 if cnt==p-1{frozen_by_c[ac[t]]+=1;if first[ac[t]]==usize::MAX{first[ac[t]]=t;}frozen_vertices+=w[t];frozen_example=Some(t);}
 }
 println!("N={} source_atoms={} palette={} AP3={} AP4={} maxF={} frozen_atoms={} frozen_vertices={} colors_with_frozen={} fully_frozen_classes={} frozen_example={:?}",n,na,p,ap3,ap4,max,hist[p-1],frozen_vertices,frozen_by_c.iter().filter(|&&x|x>0).count(),(0..p).filter(|&x|frozen_by_c[x]==atoms_by_c[x]).count(),frozen_example);
 fs::write(&a[3],first.iter().enumerate().filter(|(_,t)|**t!=usize::MAX).map(|(j,t)|format!("{} {}",j,t)).collect::<Vec<_>>().join("\n")+"\n").unwrap(); println!("hist={:?}",hist);println!("frozen_by_color={:?}",frozen_by_c);println!("atomcount_by_color={:?}",atoms_by_c);
}

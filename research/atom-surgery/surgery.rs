use std::{fs,env};
fn check_move(t:usize,b:usize,base:&[usize],c:&[usize],atoms:&[Vec<usize>],cls:&[Vec<usize>])->bool{
 let n=c.len();
 for &u in &atoms[t]{for &v in &cls[b]{
  let(x,y)=if u<v{(u,v)}else{(v,u)};
  for i in 0..4{for j in i+1..4{
   if (y-x)%(j-i)!=0{continue;}let d=(y-x)/(j-i);if x<i*d{continue;}let s=x-i*d;if s+3*d>=n{continue;}
   let mut z=[0;4];for h in 0..4{let j=s+h*d;z[h]=if base[j]==t{b}else{c[j]};}
   let neq=(z[0]==z[1])as u32+(z[0]==z[2])as u32+(z[0]==z[3])as u32+(z[1]==z[2])as u32+(z[1]==z[3])as u32+(z[2]==z[3])as u32;
   if neq>=2{return false;}
  }}
 }}
 true
}
fn mv(t:usize,a:usize,b:usize,base:&[usize],c:&mut[usize],atoms:&[Vec<usize>],cls:&mut[Vec<usize>],ac:&mut[usize]){
 assert_eq!(ac[t],a);assert!(atoms[t].iter().all(|&i|c[i]==a));
 cls[a].retain(|&i|base[i]!=t);
 for &i in &atoms[t]{c[i]=b;cls[b].push(i);} ac[t]=b;
}
fn rnd(r:&mut u64,n:usize)->usize{*r^=*r<<13;*r^=*r>>7;*r^=*r<<17;(*r as usize)%n}
fn main(){
 let a:Vec<String>=env::args().collect();let base:Vec<usize>=fs::read_to_string(&a[1]).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();let mut c:Vec<usize>=fs::read_to_string(&a[2]).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();assert_eq!(base.len(),c.len());
 let p=*base.iter().max().unwrap()+1;let q=*c.iter().max().unwrap()+1;
 let mut atoms=vec![Vec::new();p];let mut cls=vec![Vec::new();q];let mut ac=vec![usize::MAX;p];
 for i in 0..c.len(){atoms[base[i]].push(i);cls[c[i]].push(i);if ac[base[i]]==usize::MAX{ac[base[i]]=c[i];}else{assert_eq!(ac[base[i]],c[i]);}}
 let mut rng:u64=a[3].parse().unwrap();let mut live:Vec<usize>=(0..q).filter(|&i|!cls[i].is_empty()).collect();
 let mut total=0u64;let mut good_moves=0u64;let mut rollback=0;let mut dead=Vec::new();let mut accepted=Vec::new();let initial=live.len();
 for round in 0..12{
  let mut count=0;let mut order=live.clone();order.sort_by_key(|&k|cls[k].len());
  // small classes first, and randomize ties
  for &src in &order{
   if cls[src].is_empty(){continue;}
   let mut ts=cls[src].iter().map(|&i|base[i]).collect::<Vec<_>>();ts.sort_unstable();ts.dedup();
   for i in 0..ts.len(){let j=i+rnd(&mut rng,ts.len()-i);ts.swap(i,j);}
   let mut done=Vec::new();let mut fail=false;
   for t in ts{
    let mut dst=live.iter().copied().filter(|&b|b!=src).collect::<Vec<_>>();
    for i in 0..dst.len(){let j=i+rnd(&mut rng,dst.len()-i);dst.swap(i,j);}
    let mut found=None;
    for b in dst{
     total+=1;
     if check_move(t,b,&base,&c,&atoms,&cls){found=Some(b);break;}
    }
    if let Some(b)=found{mv(t,src,b,&base,&mut c,&atoms,&mut cls,&mut ac);done.push((t,b));good_moves+=1;}
    else{fail=true;break;}
   }
   if fail{for &(t,b) in done.iter().rev(){mv(t,b,src,&base,&mut c,&atoms,&mut cls,&mut ac);rollback+=1;}}
   else{assert!(cls[src].is_empty());live.retain(|&x|x!=src);dead.push(src);count+=1;accepted.extend(done.iter().map(|&(t,b)|(t,src,b)));}
  }
  println!("round={} palette={} removed={} tests={} tentative_moves={} reverted={}",round,live.len(),count,total,good_moves,rollback);
  if count==0{break;}
 }
 let mut map=std::collections::HashMap::new();let out:Vec<usize>=c.iter().map(|v|{let k=map.len();*map.entry(*v).or_insert(k)}).collect();assert_eq!(map.len(),live.len());
 fs::write(&a[4],out.iter().map(|x|x.to_string()).collect::<Vec<_>>().join(" ")+"\n").unwrap();
 fs::write(&a[5],accepted.iter().map(|(t,s,b)|format!("{} {} {}",t,s,b)).collect::<Vec<_>>().join("\n")+"\n").unwrap();
 println!("FINAL initial={} palette={} removed={} accepted={} tests={} reverted={} maxclass={}",initial,live.len(),dead.len(),accepted.len(),total,rollback,cls.iter().map(Vec::len).max().unwrap());
}

use std::{fs,env};
fn read(p:&str)->Vec<usize>{fs::read_to_string(p).unwrap().split_whitespace().map(|s|s.parse().unwrap()).collect()}
fn main(){let a:Vec<String>=env::args().collect();let base=read(&a[1]);let c=read(&a[2]);let selected=read(&a[3]);let n=c.len();let p=*c.iter().max().unwrap()+1;let na=*base.iter().max().unwrap()+1;let mut atoms=vec![Vec::new();na];for(i,&t)in base.iter().enumerate(){atoms[t].push(i);}let mut out=Vec::new();let mut tests=0u64;
for row in selected.chunks_exact(2){let col=row[0];let t=row[1];assert!(atoms[t].iter().all(|&i|c[i]==col));let mut found=vec![None;p];
 for &u in &atoms[t]{for r in 0..4{
  let max=match r{0=>(n-1-u)/3,1=>u.min((n-1-u)/2),2=>(u/2).min(n-1-u),3=>u/3,_=>0};
  for d in 1..=max{let x=u-r*d;tests+=1;let mut colors=Vec::new();
   for h in 0..4{let j=x+h*d;if base[j]!=t&&!colors.contains(&c[j]){colors.push(c[j]);}}
   if colors.len()==2{for b in colors{assert_ne!(b,col);if found[b].is_none(){found[b]=Some((x,d));}}}
  }
 }}
 for b in 0..p{if b==col{assert!(found[b].is_none());continue;}let (x,d)=found[b].expect("unblocked");out.push(format!("{},{},{},{},{}",col,t,b,x,d));}
}
fs::write(&a[4],format!("current_color,atom,target_color,start,step\n{}\n",out.join("\n"))).unwrap();
println!("N={} chosen_atoms={} blocker_rows={} AP_incidence_tests={}",n,selected.len()/2,out.len(),tests);
}

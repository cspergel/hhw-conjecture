// Propose prices only, never used for acceptance.
use std::{fs,env};
const K:usize=65;
type R=[f64;K];
type Pt=(f64,f64);
fn x(k:usize)->f64{2.54+(k as f64-32.)*0.025}
fn offset(i:usize)->f64{match i{98=>1.55,100=>1.55+1.-P-1.236,_=>1.27}}
const P:f64=0.19098300562505258;
fn main(){
    let args:Vec<_>=env::args().collect();
    let pad:f64=args[1].parse().unwrap();
    let margin:f64=args[2].parse().unwrap();
    let mut states=Vec::new();
    let mut index=[[0usize;102];102];
    for i in 2..=16{for j in i..=100{
        index[i][j]=states.len();index[j][i]=states.len();states.push((i,j));
    }}
    let n=states.len();
    let raw=fs::read("cost.tmp.npy").unwrap();
    let q=raw.len()-n*2*K*8;
    assert!(q<=256);
    let f=|i:usize,a:usize,l:usize| {
        let z=q+((i*2+a)*K+l)*8;
        f64::from_le_bytes(raw[z..z+8].try_into().unwrap())+pad
    };
    let release:Vec<R>=(0..n).map(|i|std::array::from_fn(|k|f(i,0,k))).collect();
    let need:Vec<R>=(0..n).map(|i|std::array::from_fn(|k|f(i,1,k))).collect();
    let mut prices=release.clone();
    let mut menus=Vec::new();
    for &(i,j) in &states{
        let mut sides=Vec::new();
        if i>=4&&i<=15{for (a,b) in [(i,j),(j,i)]{
            let mut v=Vec::new();
            for d in [1isize,-2]{
                let c=(a as isize+d) as usize;if c>100{continue}
                let id=index[c][b];
                let shift=if d==1{0.618-P}else{1.-1.236-P};
                for k in 0..K{v.push((x(k)+shift,id,k));}
                if c.min(b)==16{v.push((offset(c)+offset(b)+shift,id,K))}
            }
            v.sort_unstable_by(|a,b|a.0.total_cmp(&b.0));
            sides.push(v);
        }}
        menus.push(sides);
    }
    let mut newp=prices.clone();
    let mut hull:Vec<Pt>=Vec::with_capacity(150);
    for round in 0..1200{
        let mut gap=0.0f64;
        for (id,sides) in menus.iter().enumerate(){
            if sides.len()!=2{continue}
            let mut work=need[id];
            for v in sides{
                hull.clear();
                for &(z,t,k) in v {
                    let val=if k==K{0.}else{prices[t][k]};
                    if val>2.{continue}
                    if let Some(&(zz,vv))=hull.last(){if (zz-z).abs()<1e-11{
                        if vv<=val{continue}else{hull.pop();}
                    }}
                    while hull.len()>1{
                        let (a,b)=hull[hull.len()-2];let(c,d)=hull[hull.len()-1];
                        if (val-d)*(c-a)>(d-b)*(z-c){break}
                        hull.pop();
                    }
                    hull.push((z,val));
                }
                let mut at=1;
                for k in 0..K{
                    let z=x(k);
                    while at<hull.len() && z>hull[at].0{at+=1;}
                    if at>=hull.len() || z<hull[0].0{work[k]=10.;continue}
                    let (a,b)=hull[at-1];let (c,d)=hull[at];
                    let val=b+(z-a)*(d-b)/(c-a)+margin;
                    work[k]=work[k].max(val);
                }
            }
            for k in 0..K{
                let val=work[k].min(release[id][k]);
                gap=gap.max((prices[id][k]-val).abs());
                newp[id][k]=val;
            }
        }
        std::mem::swap(&mut prices,&mut newp);
        if round%100==0{println!("{} {}",round,gap);}
        if gap<margin*0.05{break}
    }
    let mut raw=Vec::new();
    for a in prices {for v in a{raw.extend(v.to_le_bytes());}}
    fs::write("endprices.tmp",raw).unwrap();
}

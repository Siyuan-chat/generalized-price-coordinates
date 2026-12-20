const input=document.querySelector('#depth')
function render(){
 const D=Number(input.value)
 // Normalize cash to the maximum on the displayed surface.
 const xy=(x,y)=>[24+310*x+160*y,210+91*x-87*y-186*(.1+.9*y)*x*(100+5*x)/105]
 const line=(f,color,width)=>'<polyline fill="none" stroke="'+color+'" stroke-width="'+width+'" points="'+Array.from({length:41},(_,i)=>f(i/40).join(',')).join(' ')+'"/>'
 let svg=''
 for(let i=0;i<=40;i++){
  svg+=line(t=>xy(t,i/40),'#12685e',i%5?.65:1.2)
  svg+=line(t=>xy(i/40,t),'#368c7d',i%5?.55:1)
 }
 let y=(D-10)/90,[a,b]=xy(1,y)
 svg+=line(t=>xy(t,y),'#c25525',3)
 svg+='<circle cx="'+a+'" cy="'+b+'" r="6" stroke="white" stroke-width="2" fill="#c25525"/>'
 svg+='<g fill="#16483f" font-family="Georgia" font-size="18" font-style="italic"><text x="127" y="279" transform="rotate(16 127 279)">Price move</text><text x="56" y="168" transform="rotate(-29 56 168)">Depth</text><text x="410" y="23">Cash</text></g>'
 const cn=document.documentElement.lang==='zh-CN';document.querySelector('#plot').innerHTML=cn?svg.replace('Price move','价格变动').replace('Depth','深度').replace('Cash','现金'):svg
 document.querySelector('#d').textContent=D
 document.querySelector('#value').textContent=(10*D).toLocaleString('en-US')+(cn?' 股   ·   $':' shares   ·   $')+(1050*D).toLocaleString('en-US')+(cn?' 现金':' cash')
}
input.oninput=render
render()

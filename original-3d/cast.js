// Cast V11. B is reserved for the original Bantay rig.
const castV11 = {
  R: ['Kuya Rod',38], M: ['Mang Bert',39], L: ['Lia',46],
  N: ['Nico',33], T: ['Aling Tess',46], Ben: ['Tito Ben',45]
}
const maps={}, loader=new T.TextureLoader()
const castReady=Promise.all(Object.keys(castV11).map(async id=>{
  const portrait=await loader.loadAsync(portraits[id])
  portrait.colorSpace=T.SRGBColorSpace
  maps[id]=portrait
}))
function expression(id,blink,lip){
  const key=id+':'+blink+':'+lip
  if(!blink&&!lip)return maps[id]
  if(maps[key])return maps[key]
  const canvas=document.createElement('canvas')
  canvas.width=320
  canvas.height=568
  const ctx=canvas.getContext('2d')
  ctx.drawImage(maps[id].image,0,0)
  if(blink){
    for(const [x,y] of [[119,154],[173,150]]){
      const r=id==='R'?18:10
      ctx.save()
      ctx.beginPath()
      ctx.ellipse(x,y,r+1,r+1,0,0,Math.PI*2)
      ctx.clip()
      ctx.drawImage(maps[id].image,x-r-1,y+r+1,2*r+2,2,x-r-1,y-r-1,2*r+2,2*r+2)
      ctx.strokeStyle='#26182e'
      ctx.lineWidth=4
      ctx.beginPath()
      ctx.moveTo(x-r,y)
      ctx.quadraticCurveTo(x,y+6,x+r,y-1)
      ctx.stroke()
      ctx.restore()
    }
  }
  if(lip){
    ctx.fillStyle='#29152a'
    ctx.beginPath()
    ctx.ellipse(150,184,19,lip===4?13:8,-.13,0,Math.PI*2)
    ctx.fill()
    ctx.fillStyle='#dd7b72'
    ctx.beginPath()
    ctx.ellipse(151,lip===4?191:188,10,lip===4?4:2,-.13,0,Math.PI*2)
    ctx.fill()
  }
  const tex=new T.CanvasTexture(canvas)
  tex.colorSpace=T.SRGBColorSpace
  return maps[key]=tex
}
function actor(id){
  if(!Object.hasOwn(castV11,id))throw Error('Unknown Cast V11 actor: '+id)
  const [name,top]=castV11[id]
  const offset=Object.keys(castV11).indexOf(id)*.41
  return walkingActor(id,DIM.standing_height[name],top,419,(t,g,speaks)=>{
    const blink=(t+offset)%3.26>3.15
    const lip=typeof speaks==='number'?(speaks>.55?4:speaks>.05?2:0):speaks?(sin(26*t)>0?4:2):0
    return {map:expression(id,blink,lip),lip}
  })
}

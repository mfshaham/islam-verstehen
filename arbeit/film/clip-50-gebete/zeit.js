// Text des Clips. Jede Zeile = eine Sprech-Einheit. cap = Untertitel, | trennt die Haeppchen.
// Zeiten (a,b) kommen aus zeiten.json (gemessene Stimme); w = Wortzeiten.
const TEXT=[
 {id:'a1',s:'Fünfzig Gebete.',cap:'50 Gebete.',gap:.12},
 {id:'a2',s:'Jeden Tag.',cap:'Jeden Tag.',gap:.38},
 {id:'a3',s:'Genau das war zuerst die Pflicht.',cap:'Genau das war|zuerst die Pflicht.',gap:.55},
 {id:'b1',s:'In der Nachtreise wird der Prophet Muhammad, Friede sei mit ihm, nach Jerusalem geführt.',cap:'In der Nachtreise|wird der Prophet|Muhammad ﷺ|nach Jerusalem geführt.',gap:.3},
 {id:'b2',s:'Und dann hinauf, durch die sieben Himmel.',cap:'Und dann hinauf,|durch die sieben Himmel.',gap:2.4},
 {id:'c1',s:'Dort oben bekommt er ein Geschenk: das Gebet.',cap:'Dort oben bekommt er|ein Geschenk:|das Gebet.',gap:.6},
 {id:'d1',s:'Auf dem Rückweg fragt ihn Musa: Was wurde dir aufgetragen?',cap:'Auf dem Rückweg|fragt ihn Musa:|„Was wurde dir aufgetragen?“',gap:.3},
 {id:'d2',s:'Fünfzig Gebete am Tag.',cap:'„50 Gebete am Tag.“',gap:.35},
 {id:'d3',s:'Musa sagt: Das schafft deine Gemeinschaft nicht. Bitte deinen Herrn um Erleichterung!',cap:'Musa sagt:|„Das schafft deine|Gemeinschaft nicht.|Bitte deinen Herrn|um Erleichterung!“',gap:.35},
 {id:'e1',s:'Er geht zurück.',cap:'Er geht zurück.',gap:.15},
 {id:'e2',s:'Es werden vierzig.',cap:'Es werden 40.',gap:.35},
 {id:'e3',s:'Musa schickt ihn wieder.',cap:'Musa schickt ihn wieder.',gap:.2},
 {id:'e4',s:'Dreißig.',cap:'30.',gap:.45},
 {id:'e5',s:'Zwanzig.',cap:'20.',gap:.45},
 {id:'e6',s:'Zehn.',cap:'10.',gap:.5},
 {id:'e7',s:'Bis es nur noch fünf sind.',cap:'Bis es nur noch|5 sind.',gap:.7},
 {id:'f1',s:'Und Allah sagt: Es sind fünf.',cap:'Und Allah sagt:|„Es sind fünf.',gap:1.5},
 {id:'f2',s:'Und es sind fünfzig.',cap:'Und es sind 50.“',gap:.75},
 {id:'f3',s:'Fünf Gebete. Mit dem Lohn von fünfzig.',cap:'5 Gebete.|Mit dem Lohn|von 50.',gap:1.1},
 {id:'g1',s:'Und war das am siebenundzwanzigsten Radschab?',cap:'',gap:.3,v:2},
 {id:'g2',s:'Dass die Reise geschah, steht im Koran. Der genaue Tag ist nicht sicher überliefert.',cap:'',gap:.7},
 {id:'h1',s:'Welches der fünf fällt dir am schwersten?',cap:'',gap:2.6,v:2},
];
if(typeof module!=='undefined')module.exports=TEXT;

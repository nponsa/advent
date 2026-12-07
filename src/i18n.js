// Interface texts in each language. Only English is filled in for now:
// any text missing in ca / zh / fr automatically falls back to English.
// {d} = day number, {n} = how many found, {share} = the Share icon, {browser} = Safari or Chrome.
// The present texts themselves live in days.js (a field can later be {en:'…', ca:'…', zh:'…', fr:'…'}).
const LANGS=[['ca','Català'],['en','English'],['zh','繁體中文'],['fr','Français']];
const HTML_LANG={ca:'ca',en:'en',zh:'zh-Hant-TW',fr:'fr'};
const T={
en:{
  title:'The advent hunt',
  sub:'24 numbers are hidden in this room. Tap one when you find it.',
  showAll:'Show all numbers', hideAll:'Hide numbers', hint:'Give me a hint', reset:'Start over',
  count:'Found {n} of 24', allFound:'All 24 found!',
  foundToast:'Day {d} found!', dayToast:'Day {d}',
  noneLeft:'You found every open day! Come back tomorrow.', around:'Number {d} is around here…',
  zoomOut:'Zoom out', hiddenNumber:'Hidden number',
  back:'← Back to the room', giftTitle:'Day {d}: a present for you', notYet:'Not yet…',
  opensTag:'Opens {d} Dec', openPresent:'Open the present',
  tapToOpen:'Tap the present to open it', opensOn:'This present opens on {d} December. Come back then!',
  cardDay:'Day {d}', prevPage:'Previous page', nextPage:'Next page',
  song:'Song', tradition:'Tradition', recipe:'Recipe', challenge:'Challenge', film:'Movie night', message:'A message for you',
  poem:'Within this room, on a winter’s night,\nTwenty-four secrets hide in sight.\nAmong the branches, beneath the glow,\nLie Christmas stories from long ago.',
  introGo:'Enter the room',
  askTitle:'Hi! What’s your name?', askSub:'So Nil knows who found what.', askPlaceholder:'Your name', askGo:'Let’s go',
  installBtn:'📲 Install app', installLead:'Play it as an app on your phone:',
  installInApp:'To get it as an app, open this page in {browser}: tap the menu (⋯ or ⋮) and choose “Open in browser”.',
  installIos:'Get it as an app: tap {share} Share, then “Add to Home Screen”.',
  installIosBar:'Get it as an app: tap {share} Share in the address bar, then “Add to Home Screen”.',
  installAndroid:'Get it as an app: open the browser menu ⋮ and choose “Install app” or “Add to Home screen”.',
  close:'Close', language:'Language'
},
ca:{},
zh:{},
fr:{}
};

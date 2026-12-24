'use strict';
// Basic opt-in: no request to Google Tag Manager before explicit measurement consent.
(() => {
 const id='GTM-MFFPJJ4H', key='careamb_measurement_v1';
 const panel=document.getElementById('measurement-panel');
 const read=()=>{try{return localStorage.getItem(key)}catch{return null}};
 const write=value=>{try{localStorage.setItem(key,value)}catch{}};
 let consent=read(),loaded=false;
 window.dataLayer=window.dataLayer||[];
 function gtag(){window.dataLayer.push(arguments)}
 gtag('consent','default',{ad_storage:'denied',analytics_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
 gtag('set','ads_data_redaction',true);
 gtag('set','allow_ad_personalization_signals',false);
 const load=()=>{
  if(loaded||consent!=='granted')return;
  // This grants optional aggregate measurement, not permission to send patient data.
  gtag('consent','update',{ad_storage:'granted',analytics_storage:'granted',ad_user_data:'denied',ad_personalization:'denied'});
  window.dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});
  const script=document.createElement('script');script.async=true;script.src='https://www.googletagmanager.com/gtm.js?id='+id;document.head.appendChild(script);loaded=true;
 };
 const visibility=()=>{if(panel)panel.hidden=consent==='granted'||consent==='denied'};
 const choose=value=>{consent=value;write(value);visibility();if(value==='granted'){load()}else if(loaded){gtag('consent','update',{ad_storage:'denied',analytics_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});location.reload()}};
 document.querySelectorAll('[data-measurement]').forEach(button=>button.addEventListener('click',()=>choose(button.dataset.measurement)));
 document.querySelectorAll('[data-measurement-open]').forEach(button=>button.addEventListener('click',()=>{if(panel){panel.hidden=false;panel.scrollIntoView({block:'center'});panel.querySelector('button')?.focus({preventScroll:true})}}));
 document.addEventListener('careamb:contact',e=>{if(consent!=='granted'||!loaded)return;const action=e.detail?.action;if(action==='contact_phone'||action==='contact_whatsapp')window.dataLayer.push({event:'careamb_'+action})});
 visibility();if(consent==='granted')load();
})();

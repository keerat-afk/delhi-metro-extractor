import stations from '../lib/stations.json' with {type:'json'};
import {sanitize} from '../lib/catalog.js';
const SOURCE='https://backend.delhimetrorail.com/api/v2/hi/lost_found_items/';
const known=new Set(stations);
export async function loadLatest(fetcher=fetch){
 const checkedAt=new Date().toISOString();
 const headers={'User-Agent':'MetroReunite-PublicDashboard/1.0','Accept':'application/json'};
 try{
  const response=await fetcher(SOURCE,{headers,signal:AbortSignal.timeout(12000),redirect:'error'});
  if([401,403].includes(response.status))return {state:'blocked',checkedAt,records:[],message:'Delhi Metro currently restricts automated access. The verified archive remains available.'};
  if(response.status===429)return {state:'rate-limited',checkedAt,records:[],message:'The source asked us to slow down. The verified archive remains available.'};
  if(!response.ok)return {state:'unavailable',checkedAt,records:[],message:'The source is temporarily unavailable. Showing the verified archive.'};
  if(!response.headers.get('content-type')?.includes('application/json'))return {state:'blocked',checkedAt,records:[],message:'The source did not return public API data. Showing the verified archive.'};
  const data=await response.json();
  if(!Number.isSafeInteger(data.count)||!Array.isArray(data.results)||data.results.length>100||data.results.some(r=>r.id==null))throw Error('Invalid source schema');
  return {state:'connected',checkedAt,sourceCount:data.count,scope:'Latest public listing page only',records:data.results.map(r=>sanitize(r,known)),message:'Latest page checked. The complete archive has its own refresh date.'};
 }catch{return {state:'unavailable',checkedAt,records:[],message:'The source could not be reached. Your archive is still available.'};}
}
export default async function handler(req,res){
 res.setHeader('Cache-Control','public, s-maxage=300, stale-while-revalidate=60');
 res.setHeader('X-Content-Type-Options','nosniff');
 if(req.method!=='GET'){res.setHeader('Allow','GET');return res.status(405).json({error:'Method not allowed'});}
 if(Object.keys(req.query??{}).length)return res.status(400).json({error:'Query parameters are not supported'});
 return res.status(200).json(await loadLatest());
}

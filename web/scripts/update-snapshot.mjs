import {readFileSync,writeFileSync} from 'node:fs';import {sanitize,mergeById} from '../lib/catalog.js';
process.stdin.setEncoding('utf8');let input='';for await(const c of process.stdin)input+=c;const update=JSON.parse(input),path='public/data/snapshot.json',old=JSON.parse(readFileSync(path));
const fresh=update.rows.map(r=>sanitize(r));const records=update.full?fresh:mergeById(old.records,fresh);
if(update.full&&(records.length!==update.sourceCount||new Set(records.map(r=>r.id)).size!==records.length))throw Error('Full coverage validation failed');
const result={...old,total:records.length,archiveAsOf:update.full?update.checkedAt:old.archiveAsOf,feedAsOf:update.checkedAt,latestSourceCount:update.sourceCount,recentIds:fresh.slice(0,100).map(r=>r.id),records};
writeFileSync(path,JSON.stringify(result));writeFileSync('lib/stations.json',JSON.stringify([...new Set(records.map(r=>r.station))].sort()));console.log(`${update.full?'Complete archive':'Recent feed'} refreshed: ${fresh.length} sanitized records; source total ${update.sourceCount}`);

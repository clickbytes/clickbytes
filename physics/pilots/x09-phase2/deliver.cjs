'use strict';
const E = require('./engine.cjs');
const rows = JSON.parse(require('node:fs').readFileSync(0,'utf8'));
function trial(row, adapted) {
  const config = E.publish(E.config('lineage'),{
    source:'MATTER',kind:'result',statement:row.title,domain:'knowledge',
    topic:'provenance',lineageMode:'shared',epistemic:row.status
  });
  if (adapted) {
    const t = config.tube;
    t.id = 'MATTER/' + row.id;
    t.origin.record = row.id;
    t.origin.revision = row.commit;
    t.scope.assumptions = row.assumes;
    t.payload.artifact_refs = row.evidence;
    const address = 'sha256:' + row.digest;
    t.evidence = [address];
    config.graph = [{id:address,parents:[],available:true}];
  }
  const {tube,epistemic,routes} = E.simulate(config,3);
  return {frame:{tube,epistemic},targets:routes.filter(r=>r.status==='received').map(r=>r.target)};
}
process.stdout.write(JSON.stringify({native:rows.map(r=>trial(r,false)),mapped:rows.map(r=>trial(r,true))}));

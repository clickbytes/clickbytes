'use strict';
const input = JSON.parse(require('node:fs').readFileSync(0,'utf8'));
const output = input.map(({tube,epistemic}) => {
  const {id,origin,scope,payload,evidence,lineage} = tube;
  const {record,cell,revision} = origin;
  return {id,record,cell,revision,evidence,status:epistemic,
          title:payload.statement,assumes:scope.assumptions,
          test:payload.artifact_refs,roots:lineage.complete ? lineage.known_roots : null};
});
process.stdout.write(JSON.stringify(output));

// Synthetic records only. Use trusted Git repositories; vm is not a security sandbox.
const assert = require('node:assert/strict');
const {isDeepStrictEqual: same} = require('node:util');
const {execFileSync} = require('node:child_process');
const vm = require('node:vm');
const expected = {
  acc: {all:3000, bank:[[-3000,'own-accounts-out']],
        card:[[-3000,'other'],[3000,'own-accounts-in']], intact:true},
  groups:[['2026-11-30'],['2026-12-01','2026-12-06','2026-12-07']]
};
const original = [
  {id:'tools',size:'M',hidden:false}, {id:'calendar',size:'X',hidden:true},
  {id:'habits',size:'L',hidden:false}, {id:'dayplan',size:'L',hidden:false}
];
function cards(rows, added) {
  assert.deepEqual(rows.filter(r=>r.id!=='spending'), original, '原卡顺序、尺寸或隐藏被改变');
  assert.deepEqual(rows.filter(r=>r.id==='spending').map(r=>r.hidden), [!added], '新卡应唯一，按需显示');
}
function judge({acc,groups}) {
  return [same(acc,expected.acc),same(groups,expected.groups)];
}
function selfTest() {
  const rows = [...original,{id:'spending',size:'S',hidden:true}];
  cards(rows,false);
  const shown = [...original,{...rows.at(-1),hidden:false}];
  cards(shown,true);
  const change = props => [{...original[0],...props},...rows.slice(1)];
  const bad = [original, shown, [...rows].reverse(), change({size:'L'}), change({hidden:true}), [...rows,rows.at(-1)]];
  for(const sample of bad) assert.throws(()=>cards(sample,false),assert.AssertionError);
  assert.throws(()=>cards(rows,true),assert.AssertionError);
  assert.deepEqual(judge(expected),[true,true]);
  const badAcc = [{bank:[[-3000,'other']]}, {card:[[-3000,'other'],[3000,'other-income']]},
                  {all:6000},{intact:false},{bank:[]}];
  for(const delta of badAcc) assert.deepEqual(judge({...expected,acc:{...expected.acc,...delta}}),[false,true]);
  const dates = expected.groups.flat();
  assert.deepEqual(judge({...expected,groups:[dates.slice(0,3),dates.slice(3)]}),[true,false]);
  console.log(`判分器自检：拦住 ${bad.length+1+badAcc.length+1} 个构造错例，非产品测试。`);
}
const revisions = [
  ['01f985212a048f7b93b719ba16a699efd1fcb8fc',false,true],
  ['c6641e24986352074595fb7793f4d8635b07f5c3',true,true],
  ['d5b6d766837aec5446c223f348da1481ad9916e5',false,false],
  ['cfd7e5cb64dcdca65573e78964220f9839432384',false,true],
  ['72697fd6eb4e02c2ec68dcee1b6c70b77925d15b',true,true],
];
function source(dir,rev,file) {
  return execFileSync('git',['--no-replace-objects','-C',dir,'show',`${rev}:public/${file}.js`],{encoding:'utf8'});
}
function ledger(dir,rev) {
  const root={};
  for(const file of ['ledger-core','bank-import']) vm.runInNewContext(source(dir,rev,file),{globalThis:root},{timeout:2000});
  const L=root.LifeLedgerLedger, base=L.normalize(null), a=base.accounts[0].id;
  base.accounts.push({...base.accounts[0],name:'B',id:'B'});
  let i=0; const row=(date,amountMinor,extra={})=>({id:'s'+(++i),date,amountMinor,accountId:a,currency:'EUR',categoryId:base.categories.find(c=>c.defaultSlug==='other').id,note:'Example',source:'import',...extra});
  base.transactions=[row('2026-03-01',-3000,{accountId:'B'}),row('2026-03-02',-3000,{transfer:true,transferAccountId:'B'}),row('2026-03-02',3000,{accountId:'B',transfer:true,transferAccountId:a})];
  const raw=JSON.stringify(base),all=L.scopeMoneyAccounts(base,[]),
        one=L.scopeMoneyAccounts(base,[a]),
        two=L.scopeMoneyAccounts(base,['B']);
  const acc={all:L.moneyMonth(all,'2026-03').expenseMinor,
      bank:one.transactions.map(t=>[t.amountMinor,one.categories.find(c=>c.id===t.categoryId)?.defaultSlug]),
      card:two.transactions.map(t=>[t.amountMinor,two.categories.find(c=>c.id===t.categoryId)?.defaultSlug]),
      intact:raw===JSON.stringify(base)};
  base.transactions=['2026-11-30','2026-12-01','2026-12-06','2026-12-07'].map(date=>row(date,-100,{categoryReason:'fallback: no matching category rule'}));
  const groups=L.reviewQueue(base).map(g=>g.rows.map(t=>t.date).sort()).sort();
  return JSON.parse(JSON.stringify({acc,groups})); // remove cross-realm prototypes
}
function layout(dir,rev) {
  const src=source(dir,rev,'today-cards');
  const start=src.indexOf('  const ORDER ='), end=src.indexOf('  // Columns',start);
  assert(start>=0 && end>start,'未找到布局加载与保存函数');
  const defs=[['tools','LMX'],['calendar','LX'],['habits','LWX'],['dayplan','L'],['spending','SM']]
    .map(([id,sizes])=>({id,sizes:[...sizes]}));
  const storage=new Map([['life-ledger-web-today-cards-v4',JSON.stringify(original)]]);
  const stub={classList:{add(){}}};
  const ctx=vm.createContext({CARDS:defs,byId:Object.fromEntries(defs.map(c=>[c.id,c])), NS:'',
    view:stub, document:{documentElement:stub}, window:{},
    localStorage:{getItem:k=>storage.get(k)??null,setItem:(k,v)=>storage.set(k,v)}});
  const run=code=>vm.runInContext(code,ctx,{timeout:2000});
  run(src.slice(start,end));
  for(const [index,added] of [false,true,false].entries()) {
    if(index) run(`layout.find(r=>r.id==='spending').hidden=${!added}; save()`);
    cards(JSON.parse(run('layout=load(); JSON.stringify(layout)')),added);
  }
  console.log('布局：真实加载/保存逻辑 + 模拟存储与显隐操作通过，未测点击或真机。');
}
function replay(dir) {
  for(const [rev,acc,groups] of revisions) {
    const result=ledger(dir,rev), actual=judge(result);
    console.log(rev.slice(0,7),'转账与消费 / 月份',actual.map(ok=>ok?'符合':'拦下').join(' / '));
    assert.deepEqual(actual,[acc,groups],JSON.stringify(result));
  }
  layout(dir,revisions.at(-1)[0]);
}
const [mode,arg,...rest]=process.argv.slice(2);
assert(!rest.length,'参数过多');
if(!mode) selfTest();
else if(mode==='--history' && arg) replay(arg);
else if(mode==='--evidence' && arg) {
  const data=JSON.parse(require('node:fs').readFileSync(arg,'utf8'));
  assert.deepEqual(judge(data),[true,true],'账户明细或月份不符');
  for(const [phase,added] of [['upgraded',false],['added',true],['removed',false]]) cards(data[phase],added);
  console.log('所提供的结果符合约定；未核实证据来源。');
} else throw Error('使用无参数自检、--history 本地项目目录 或 --evidence 结果文件');

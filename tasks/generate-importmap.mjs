import { Generator } from '@jspm/generator';

const generator = new Generator({
  defaultProvider: 'nodemodules',
  env: ['browser', 'production'],
});

await generator.install('@reduxjs/toolkit');
console.log(JSON.stringify(await generator.getMap(), null, 2));

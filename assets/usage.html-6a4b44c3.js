import{_ as n}from"./plugin-vue_export-helper-c27b6911.js";import{o as s,c as a,f as e}from"./app-6c96145a.js";const t={},i=e(`<h3 id="basic-usage-example" tabindex="-1"><a class="header-anchor" href="#basic-usage-example" aria-hidden="true">#</a> Basic Usage Example</h3><div class="language-python line-numbers-mode" data-ext="py"><pre class="language-python"><code><span class="token keyword">import</span> aieda
<span class="token keyword">from</span> aieda<span class="token punctuation">.</span>workspace <span class="token keyword">import</span> workspace_create
<span class="token keyword">from</span> aieda<span class="token punctuation">.</span>flows <span class="token keyword">import</span> RunIEDA<span class="token punctuation">,</span> DataGeneration
<span class="token keyword">from</span> aieda<span class="token punctuation">.</span>analysis <span class="token keyword">import</span> CellTypeAnalyzer
<span class="token keyword">from</span> aieda<span class="token punctuation">.</span>ai <span class="token keyword">import</span> TabNetTrainer

<span class="token comment"># Create workspace</span>
workspace <span class="token operator">=</span> workspace_create<span class="token punctuation">(</span>directory<span class="token operator">=</span><span class="token string">&quot;./my_design&quot;</span><span class="token punctuation">,</span> design<span class="token operator">=</span><span class="token string">&quot;gcd&quot;</span><span class="token punctuation">)</span>

<span class="token comment"># Run EDA flow</span>
run_ieda <span class="token operator">=</span> RunIEDA<span class="token punctuation">(</span>workspace<span class="token punctuation">)</span>
run_ieda<span class="token punctuation">.</span>run_flows<span class="token punctuation">(</span><span class="token punctuation">)</span>

<span class="token comment"># Generate training data</span>
data_gen <span class="token operator">=</span> DataGeneration<span class="token punctuation">(</span>workspace<span class="token punctuation">)</span>
data_gen<span class="token punctuation">.</span>generate_vectors<span class="token punctuation">(</span><span class="token punctuation">)</span>

<span class="token comment"># Perform analysis</span>
analyzer <span class="token operator">=</span> CellTypeAnalyzer<span class="token punctuation">(</span><span class="token punctuation">)</span>
analyzer<span class="token punctuation">.</span>analyze<span class="token punctuation">(</span><span class="token punctuation">)</span>

<span class="token comment"># Train AI model</span>
trainer <span class="token operator">=</span> TabNetTrainer<span class="token punctuation">(</span><span class="token punctuation">)</span>
trainer<span class="token punctuation">.</span>train<span class="token punctuation">(</span><span class="token punctuation">)</span>
</code></pre><div class="line-numbers" aria-hidden="true"><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div></div></div><h3 id="running-tests" tabindex="-1"><a class="header-anchor" href="#running-tests" aria-hidden="true">#</a> Running Tests</h3><div class="language-bash line-numbers-mode" data-ext="sh"><pre class="language-bash"><code><span class="token comment"># Test iEDA backend</span>
python test/test_ieda_backend.py

<span class="token comment"># Test design-level analysis</span>
python test/test_analysis_design.py

<span class="token comment"># Test AI model training</span>
python test/test_ai_task_placement.py
</code></pre><div class="line-numbers" aria-hidden="true"><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div><div class="line-number"></div></div></div>`,4),p=[i];function o(c,l){return s(),a("div",null,p)}const u=n(t,[["render",o],["__file","usage.html.vue"]]);export{u as default};

# LocalDev Workflow Graph

```mermaid
%%{init: {'flowchart': {'curve': 'linear'}}}%%
graph TD;
	__start__([<p>__start__</p>]):::first
	architect(architect)
	coder(coder)
	reviewer(reviewer)
	writer(writer)
	checker(checker)
	__end__([<p>__end__</p>]):::last
	__start__ --> architect;
	architect --> coder;
	writer --> checker;
	coder -.-> reviewer;
	coder -. &nbsp;end&nbsp; .-> __end__;
	reviewer -.-> coder;
	reviewer -.-> writer;
	checker -.-> coder;
	checker -. &nbsp;end&nbsp; .-> __end__;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc

```

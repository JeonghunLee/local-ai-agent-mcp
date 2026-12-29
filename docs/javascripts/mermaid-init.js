// Add the ELK layout, which Mermaid does not contain. It is loaded only when a diagram begins with "layout: elk".
const ELK = "https://cdn.jsdelivr.net/npm/@mermaid-js/layout-elk@0.2.0/dist/mermaid-layout-elk.esm.min.mjs";
mermaid.registerLayoutLoaders([
    { name: "elk", algorithm: "elk.layered", loader: async () => (await import(ELK)).default[0].loader() }
]);

// Material for MkDocs calls mermaid.initialize() again with its own options.
// Add the site defaults to every call, so that they are not lost.
const mermaidInitialize = mermaid.initialize;
mermaid.initialize = (options = {}) =>
    mermaidInitialize({
        ...options,
        flowchart: { curve: "step", ...options.flowchart }
    });

mermaid.initialize({
    startOnLoad: true,
    securityLevel: "loose",
    flowchart: {
        htmlLabels: true
    }
});

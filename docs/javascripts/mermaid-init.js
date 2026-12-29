// Add the ELK layout, which Mermaid does not contain. It is loaded only when a diagram begins with "layout: elk".
const ELK = "https://cdn.jsdelivr.net/npm/@mermaid-js/layout-elk@0.2.0/dist/mermaid-layout-elk.esm.min.mjs";
mermaid.registerLayoutLoaders([
    { name: "elk", algorithm: "elk.layered", loader: async () => (await import(ELK)).default[0].loader() }
]);

// Boxes and groups have round corners.
// "class A,B same" gives small boxes the same width, whatever their text is, and "wide" the large ones.
const BOXES = `
    .node rect, .cluster rect, rect.actor { rx: 8px; ry: 8px; }
    .same .nodeLabel { display: inline-block; min-width: 7em; }
    .wide .nodeLabel { display: inline-block; min-width: 12em; }`;

// Material for MkDocs calls mermaid.initialize() again with its own options.
// Add the site defaults to every call, so that they are not lost.
const mermaidInitialize = mermaid.initialize;
mermaid.initialize = (options = {}) =>
    mermaidInitialize({
        ...options,
        themeCSS: (options.themeCSS ?? "") + BOXES,
        flowchart: { curve: "step", ...options.flowchart }
    });

mermaid.initialize({
    startOnLoad: true,
    securityLevel: "loose",
    flowchart: {
        htmlLabels: true
    }
});

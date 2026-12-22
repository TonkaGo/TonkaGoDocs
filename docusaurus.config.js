module.exports = {
 favicon: "tonkago-mono.svg",
 title: "TonkaGo", tagline: "CMS documentation",
 url: "https://tonkago.github.io", baseUrl: "/TonkaGoDocs/",
 trailingSlash: true, onBrokenLinks:"throw",
 markdown:{format:"md"},
 presets:[["classic",{docs:{routeBasePath:"/", sidebarPath:require.resolve("./sidebars.js")},blog:false,theme:{customCss:require.resolve("./theme.css")}}]],
 themes:[[require.resolve("@easyops-cn/docusaurus-search-local"),{
  docsRouteBasePath:"/", indexBlog:false, language:"en",
  hashed:"filename", highlightSearchTermsOnTargetPage:true,
  searchBarShortcut:true, searchBarShortcutHint:true
 }]],
 themeConfig:{navbar:{title:"TonkaGo Docs",items:[
  {to:"/Core/editables",label:"Editables",position:"left"},
  {to:"/Studio/guide",label:"Studio",position:"left"},
  {to:"/Core/updates",label:"Updates",position:"left"},
  {href:"https://github.com/TonkaGo",label:"GitHub",position:"right"}
 ]}}
};

/* ============================================================
   GREEN LEGACY ENTERPRISES: everything that changes lives here.
   Edit the text between the quotes. Leave a field "" to hide it.
   Every service description below comes from Green Legacy's own flyer.
   ============================================================ */
window.GL = {
  businessName: "Green Legacy Enterprises",
  tagline: "Built by Will. Carried by Generations.",
  phone: "(616) 634-5738",
  email: "",           // optional. Leave "" and requests go by text message.
  serviceArea: "Grand Rapids, Wyoming, Kentwood and surrounding areas",
  owner: "",
  facebook: "",
  instagram: "",
  promises: ["Reliable", "Professional", "Affordable", "Quality work"],

  // show: false hides a service everywhere (its page, the menu and the home page).
  // Basic Plumbing and Basic Electrical are OFF until the license question is answered (see README).
  services: [
    { slug: "grass-cutting", name: "Grass Cutting", season: "Growing season", icon: "mower", show: true,
      blurb: "Keep your lawn looking its best.",
      ask: ["Your address", "About how big the yard is, or a photo", "How often you want it cut"] },
    { slug: "leaf-removal", name: "Leaf Removal", season: "Fall", icon: "leaf", show: true,
      blurb: "Clean, safe and tidy properties.",
      ask: ["Your address", "Front yard, back yard or both", "A photo of the leaves if you can"] },
    { slug: "snow-removal", name: "Snow Removal", season: "Winter", icon: "snow", show: true,
      blurb: "Reliable snow clearing for your home or business.",
      ask: ["Your address, and whether it's a home or a business", "What needs clearing: driveway, walks, lot", "One-time or all season"] },
    { slug: "appliance-delivery-installation", name: "Appliance Delivery & Installation", season: "All year", icon: "truck", show: true,
      blurb: "Delivery, professional installation and removal of old appliances.",
      ask: ["Which appliance, and where it's coming from", "Whether the old one needs to go", "Stairs or tight spots at your place"] },
    { slug: "furniture-assembly", name: "Furniture Assembly", season: "All year", icon: "tools", show: true,
      blurb: "Fast and dependable assembly for home or office furniture.",
      ask: ["What you need assembled (a link or photo helps)", "How many pieces", "Home or office"] },
    { slug: "basic-plumbing", name: "Basic Plumbing", season: "All year", icon: "faucet", show: false,
      blurb: "Common repairs, fixture installation and minor plumbing services.",
      ask: ["What's going on, or what you want installed", "A photo of the fixture or problem", "Whether water is leaking right now"] },
    { slug: "basic-electrical", name: "Basic Electrical", season: "All year", icon: "outlet", show: false,
      blurb: "Light fixtures, outlets, switches and other minor electrical work.",
      ask: ["What you want installed or fixed", "A photo of the fixture, outlet or switch", "How many"] },
    { slug: "handyman", name: "Handyman Services", season: "All year", icon: "hammer", show: true,
      blurb: "General repairs, maintenance and a variety of home improvement tasks.",
      ask: ["A short list of what needs doing", "Photos help", "When works for you"] }
  ],

  siteUrl: "",
  developerCredit: "Website by SAP Development Solutions, LLC"
};

module.exports =  [
        { 
        text: 'Introduce',
        icon: "introduce",
        link:'/docs/Introduce',
    },
    { 
        text: 'Install', 
        icon: "install",
        link:"/docs/Install"
    },
    {
        text: 'Example',
        icon: "use-guide",
        link: '/docs/Example/'
    },

    {
        text: 'API reference',
        icon: "use-guide",
        children: [
            {
                text: 'Geo Processing',
                children: [
                    {text: 'gio', link: '/docs/UserGuide/gio/'},
                    {text: 'crs', link: '/docs/UserGuide/crs/'},
                    {text: 'driver', link: '/docs/UserGuide/driver/'},
                    {text: 'smc', link: '/docs/UserGuide/smc/'},
                ]
            }, 
            {
                text: 'Array Algorithm',
                children: [
                    {text: 'climet', link: '/docs/UserGuide/climet/'},
                    {text: 'rsvi', link: '/docs/UserGuide/rsvi/'},
                    {text: 'math', link: '/docs/UserGuide/math/'},
                ]
            }, 
            {
                text: 'Cartography',
                children: [
                    {text: 'carto', link: '/docs/UserGuide/carto/'},
                ]
            },
            {
                text: 'Other Tools',
                children: [
                    {text: 'etools', link: '/docs/UserGuide/etools/'},
                    {text: 'const', link: '/docs/UserGuide/const/'},
                ]
            }, 
        ]
    },
    {
        text: 'Release Notes',
        icon: "update",
        link: '/docs/Update/'
    },
    {
        text: 'Support',
        icon: "support",
        link: '/docs/Support'
    },
  ]

// [  

//     { 
//         text: 'Install', 
//         icon: "fab fa-instalod",
//         link:"/Install.md"
//     },

//     // {
//     //     text: '功能探索',
//     //     icon: "fas fa-toolbox",
//     //     link: '/Explore/'
//     // },

//     {
//         text: 'User Guide',
//         icon: "fa-brands fa-yelp",
//         items: [
//             {text: 'climet', link: '/UserGuide/climet/'},
//             {text: 'rsvi', link: '/UserGuide/rsvi/'},
//             {text: 'math', link: '/UserGuide/math/'},
//             {text: 'crs', link: '/UserGuide/crs/'},
//             {text: 'driver', link: '/UserGuide/driver/'},
//             {text: 'gio', link: '/UserGuide/gio/'},
//             {text: 'smc', link: '/UserGuide/smc/'},
//             {text: 'etools', link: '/UserGuide/etools/'},
//             {text: 'const', link: '/UserGuide/const/'},
//          ]
//     },

//     {
//         text: 'Release Notes',
//         icon: "fas fa-arrow-up",
//         link: '/Update/'
//     },
//     {
//         text: 'Support',
//         icon: "fa-solid fa-paper-plane",
//         link: '/Support/'
//     },

// ]
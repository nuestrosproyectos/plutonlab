# Genera catalogo/productos.csv a partir del inventario sacado de plutonlab.es el 7-dic-2026
# (datos leídos en Chrome: páginas /camisetas, /tazas-y-botellas, /calcetines, /catalogo y store-products-sitemap.xml)
import csv, pathlib

AD = "Talla: S/M/L/XL · Color: blanco, rosa, azul cielo, verde menta, amarillo, lila, melocotón, gris"
NI = "Talla: 2-4/4-6/6-8/8-10/10-12 años · Color: blanco, rosa, azul cielo, verde menta, amarillo, lila, melocotón, gris"

# (url_actual, nombre, linea, precio, opciones, fotos, estado, marca_ajena, accion, nota)
R = [
("rock-con-lazo-rosa-1","Rock con lazo rosa","Camisetas",17.5,AD,"b2cbaf_531f0117998345019638431277b824e5~mv2.webp","a la venta","","mantener",""),
("reloj-pared-sublimable","Reloj de pared personalizado","Hogar",35,"","b2cbaf_517e9267039740828f18ae3e6604d7ab~mv2.jpg","sin página de línea","","mantener","precio del carrusel del catálogo"),
("n10-reno-rockero-infantil","N10 Reno rockero · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_643aaf2fdef74d92bd5b1f086e0e6de2~mv2.png","diseño a 0 €","","convertir en diseño","no es un producto: es un diseño para la camiseta infantil de Navidad (16,90 €)"),
("calcetines-mascota","Calcetines Mascota","Calcetines",10,"","b2cbaf_48824146e5bf4b228abb33cf320f5a20~mv2.png","a la venta","","mantener","candidato a «tu mascota en unos calcetines»"),
("n06-pingüino-de-nieve-infantil","N06 Pingüino de nieve · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_5b23e166405945e091a3b060e3d9610c~mv2.png","diseño a 0 €","","convertir en diseño",""),
("n07-capibara-noel-infantil","N07 Capibara Noel · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_1057aaacfd9c424c9062e693578b5774~mv2.png","diseño a 0 €","","convertir en diseño",""),
("auriculares-coloridos-1","Auriculares coloridos","Camisetas",17.5,AD,"b2cbaf_9ce675cab3ad456ca10e013f630087cb~mv2.webp","a la venta","","mantener",""),
("silueta-anime-1","Silueta anime","Camisetas (niño)",15.5,NI,"b2cbaf_8980cc5453c747aea178099ef82ece7f~mv2.webp","a la venta","revisar","revisar","comprobar que no es un personaje de anime conocido"),
("a07-santa-sin-frenos-adulto","A07 Santa sin frenos · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_0f770bc44525430daec91e4d110b6c0c~mv2.png","diseño a 0 €","","convertir en diseño","diseño para la camiseta adulta de Navidad (19,90 €)"),
("a06-vaca-navideña-adulto","A06 Vaca navideña · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_d8bf0d937ae041879992c5cf4efd6f9d~mv2.png","diseño a 0 €","","convertir en diseño",""),
("n03-gatito-de-nochebuena-infantil","N03 Gatito de Nochebuena · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_1d5e1f48ad73481282d604d109c8fa0e~mv2.png","diseño a 0 €","","convertir en diseño",""),
("chica-entre-libros-1","Chica entre libros","Camisetas",17.5,AD,"b2cbaf_9fad9e8c4019467b9bd53eb5483c1873~mv2.webp","a la venta","","mantener",""),
("dragón-gamer-1","Dragón gamer","Camisetas",17.5,AD,"b2cbaf_6d24a616667e4685bcdb9c6bf2f83a95~mv2.webp","a la venta","","mantener",""),
("taza-cuchara","Taza cuchara","Tazas y botellas",15,"","b2cbaf_91c36340c1df416b856e7e0502a04265~mv2.jpg","a la venta","","mantener",""),
("calcetines-gym","Calcetines Gym","Calcetines",10,"","b2cbaf_9b2c1b3e9e0e4d1cab696d3759339aaf~mv2.png","a la venta","","mantener",""),
("taza-3d-ovejillas-musicales","Taza 3D Ovejillas musicales","Tazas y botellas",13,"","b2cbaf_1b5d719d84974074a30c758e56369aa4~mv2.jpg","a la venta","","mantener",""),
("cojín-personalizado-de-navidad-1","Cojín personalizado de Navidad","Navidad",None,"","","agotado","","revisar","sin foto ni precio; agotado"),
("botella-acero-inox-musical","Botella Acero Inox Musical","Tazas y botellas",13,"","b2cbaf_dac2ee335512406285b704006a6c70f2~mv2.jpg","a la venta","","mantener",""),
("calcetines-calavera-rosa","Calcetines calavera rosa","Calcetines",10,"","b2cbaf_0ff2e9e8a77e4806b5712074d50d0ab0~mv2.jpg","a la venta","","mantener",""),
("n08-conejito-de-chocolate-infantil","N08 Conejito de chocolate · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_f6ed4b738c3a4ecb9323f204bd212f99~mv2.png","diseño a 0 €","","convertir en diseño",""),
("grinch-mode-1","Grinch Mode","Camisetas",17.5,AD,"b2cbaf_3b72b4c7eb7442fda3576b21c40e7321~mv2.webp","a la venta","SÍ (Grinch)","retirar","marca y personaje ajeno"),
("puzzle-personalizado-de-navidad-1","Puzzle personalizado de Navidad","Navidad",None,"","","agotado","","revisar","sin foto ni precio; agotado"),
("a01-gato-de-navidad-adulto","A01 Gato de Navidad · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_bdadd245b5de4821b0927ae32b68a7f0~mv2.png","diseño a 0 €","","convertir en diseño",""),
("gatos-y-gaming-1","Gatos y gaming","Camisetas",17.5,AD,"b2cbaf_d3560697aa264c1b9dc21b2851e83955~mv2.webp","a la venta","","mantener",""),
("calcetines-diseño-08-1","Calcetines diseño dinosaurios","Calcetines",12.9,"","b2cbaf_a2634105699e433ebbd1a0f63d49dcf9~mv2.jpg","a la venta","","mantener",""),
("read-lift-repeat-1","Read Lift Repeat","Camisetas",17.5,AD,"b2cbaf_290cc42fcb674507b3fe4e23ad1b8fe9~mv2.webp","a la venta","","mantener",""),
("mi-banda-favorita","Mi banda favorita","Tazas y botellas",12,"","b2cbaf_fb726461576340a4b9c2ffd472537d8a~mv2.jpg","a la venta","revisar","revisar","comprobar que la foto no lleva logo de un grupo real"),
("mando-arcoíris-1","Mando arcoíris","Camisetas",17.5,AD,"b2cbaf_58324a022b394ca5a421f8932464dcca~mv2.webp","a la venta","","mantener",""),
("taza-cerámica-premium","Taza cerámica premium (universo)","Tazas y botellas",12,"","b2cbaf_45f4c2233781496f8869a08518ceb75f~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("freedom-rocks-1","Freedom Rocks","Camisetas",17.5,AD,"b2cbaf_65dafde9ccd54cc7a6e98db4d13ad0f6~mv2.webp","a la venta","","mantener",""),
("n09-pequeño-travieso-infantil","N09 Pequeño travieso · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_f1cc62869d4c4355b24c53df60d49ee9~mv2.png","diseño a 0 €","","convertir en diseño",""),
("meñique-prometido-1","Meñique prometido","Camisetas",17.5,AD,"b2cbaf_64cbd8a2c5f740faab309e1a778776d4~mv2.webp","a la venta","","mantener",""),
("n05-unicornio-de-navidad-infantil","N05 Unicornio de Navidad · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_ce2329fe160145d1ba71fc47374b4159~mv2.png","diseño a 0 €","","convertir en diseño",""),
("mickey-con-corona-1","Mickey con corona","Camisetas",17.5,AD,"b2cbaf_4d008dde83b549959b3e8c8e70258fd1~mv2.webp","a la venta","SÍ (Disney/Mickey)","retirar","marca y personaje ajeno"),
("calcetines-pareja-animada","Calcetines pareja animada","Calcetines",10,"","b2cbaf_c3a1f871ba0444409ac7c9b9da50920d~mv2.png","a la venta","","mantener",""),
("modo-relax-1","Modo Relax","Camisetas",17.5,AD,"b2cbaf_11a2264b2c9d489b81f6f7bd59ea30a1~mv2.webp","a la venta","","mantener",""),
("camiseta-personalizada-de-navidad-1","Camiseta personalizada de Navidad","Navidad",None,"","","agotado","","revisar","duplicado vacío de las camisetas de Navidad; agotado"),
("taza-graciosa-flork-café","Taza graciosa Flork café","Tazas y botellas",10,"","b2cbaf_91a72aca74ab40b7b210f34234032b63~mv2.jpg","a la venta","SÍ (Flork)","retirar","marca ajena"),
("esqueleto-gamer-1","Esqueleto gamer","Camisetas",17.5,AD,"b2cbaf_b1781213f5894957ac48ac54a11f8854~mv2.webp","a la venta","","mantener",""),
("calcetines-diseño-06-1","Calcetines diseño cool","Calcetines",12.9,"","b2cbaf_11ecdd5a236447b4b29d820a7720e5ef~mv2.jpg","a la venta","","mantener",""),
("calcetines-diseño-07-1","Calcetines dino","Calcetines",12.9,"","b2cbaf_e34df9e745e44b8f83f67e6b8d940190~mv2.jpg","a la venta","","mantener",""),
("taza-bebida-favorita","Taza bebida favorita","Tazas y botellas",12,"","b2cbaf_6fba96566d9f4f7981c567501a593b21~mv2.jpg","a la venta","revisar","revisar","comprobar que no sale el logo de una bebida real"),
("cuadro-cerámico-minimalista","Cuadro cerámico minimalista","Hogar",18,"","b2cbaf_5a22955cc60240ca8c521dbacd053028~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("rock-n-roll-cat-1","Rock N Roll Cat","Camisetas",17.5,AD,"b2cbaf_e65a3a1679b44b1cbc89e3c663112b3b~mv2.webp","a la venta","","mantener",""),
("llavero-personalizado-sublimación","Llavero personalizado","Hogar",8,"","b2cbaf_24254b2cf20a4fb89ea5e6675857a88e~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("taza-brown-sugar","Taza Brown Sugar","Tazas y botellas",10,"","b2cbaf_c5f30ee184ff420699c6089b27128a74~mv2.jpg","a la venta","","mantener",""),
("rock-neón","Rock neón","Camisetas",17.5,AD,"b2cbaf_b14db034f0d44afd89dc62992541cd95~mv2.webp b2cbaf_8068e9c5af0d441996cd2bdfb47a75bb~mv2.webp","a la venta","","mantener",""),
("caja-recuerdos-memorabilia","Caja de recuerdos","Hogar",32,"","b2cbaf_ed0b51c44ebd4eaeae9c86c850a5837d~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("stay-wild-moon-child-1","Stay Wild Moon Child","Camisetas",17.5,AD,"b2cbaf_571a1080bde24306831a5dc1c7062b7e~mv2.webp","a la venta","","mantener",""),
("taza-de-perritos-y-corazones","Taza de perritos y corazones","Tazas y botellas",10,"","b2cbaf_5b80e49877c740028b6818559e1e412b~mv2.jpg","a la venta","","mantener",""),
("taza-frase-motivadora","Taza frase motivadora","Tazas y botellas",10,"","b2cbaf_17ef362b435f44b582f5be57f017fb23~mv2.jpg","a la venta","","mantener",""),
("a10-zorro-de-invierno-adulto","A10 Zorro de invierno · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_8aa30423dfd64c74a2b4beabc7099045~mv2.png","diseño a 0 €","","convertir en diseño",""),
("love-gamer","LOVE gamer","Camisetas",18,AD,"b2cbaf_5567d75783ff45c383a544ae6344a2a9~mv2.webp","a la venta","","fusionar","misma foto que «LOVE gamer neón» pero a 18 €: dejar uno"),
("n04-dino-navidad-infantil","N04 Dino Navidad · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_4fce6369a57245a3ad1ad1e916b8aa67~mv2.png","diseño a 0 €","","convertir en diseño",""),
("gato-y-café-1","Gato y café","Camisetas",17.5,AD,"b2cbaf_a0d244b454774b0190ddf6edc5c0a555~mv2.jpg","a la venta","","mantener",""),
("taza-3d-pajarillos","Taza 3D Pajarillos","Tazas y botellas",13,"","b2cbaf_4714aeaba7c94703ae362404a0cc7312~mv2.jpg","a la venta","","mantener",""),
("cojín-decorativo-personalizado","Cojín decorativo personalizado","Hogar",28,"","b2cbaf_6f5cecb0cc034e9e8d089ad1093a02b7~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("gato-lunar-1","Gato lunar","Camisetas",17.5,AD,"b2cbaf_8013ea9ed252478cbae1d8950fda8baf~mv2.webp","a la venta","","mantener",""),
("botella-acero-inox-personalizada","Botella acero inox personalizada","Tazas y botellas",13,"","b2cbaf_0bf4bcf8156f48e194b5b715dd953cb2~mv2.jpg","a la venta","","mantener",""),
("calcetines-pop-art-psicodélicos","Calcetines pop art psicodélicos","Calcetines",10,"","b2cbaf_81e60462db6c42ecb438db0714e4a816~mv2.png","a la venta","","mantener",""),
("taza-3d-love","Taza 3D Love","Tazas y botellas",13,"","b2cbaf_a3d027c2ea5f46edacf6596071b485ab~mv2.jpg","a la venta","","mantener",""),
("pixel-gamer-niño-1","Pixel gamer - niño","Camisetas (niño)",15.5,NI,"b2cbaf_2c39d8b2e5c1447b8c27da3bf29fd322~mv2.webp","a la venta","revisar","revisar","comprobar que no copia un personaje de videojuego"),
("calcetines-florales","Calcetines florales","Calcetines",10,"","b2cbaf_efbdefd1b1ac416cb270f8bc177fe77d~mv2.png","a la venta","","mantener",""),
("avión-entre-flores-1","Avión entre flores","Camisetas",17.5,AD,"b2cbaf_0bc7d96d31d8496b9304e89482c622a2~mv2.webp","a la venta","","mantener",""),
("mousepad-ergonómico-textil","Alfombrilla de ratón personalizada","Hogar",15,"","b2cbaf_ecdf2ccba7224d4cbba06d60276549a8~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("portarretratos-sublimado-madera","Portarretratos de madera","Hogar",25,"","b2cbaf_7ee573343609499fa08b84fc7338f08e~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("minimal-montaña-1","Minimal montaña","Camisetas",17.5,AD,"b2cbaf_b15e7540437e4532ad383641dbcc4da3~mv2.webp","a la venta","","mantener",""),
("calcetines-dinosaurio-divertido","Calcetines dinosaurio divertido","Calcetines",10,"","b2cbaf_dddb52eeb0994771a2b347ddf9cc92a9~mv2.png","a la venta","","mantener",""),
("anime-colorido-1","Anime colorido","Camisetas",17.5,AD,"b2cbaf_1ea8d34c5c334fa593632d7bffa2fb68~mv2.webp","a la venta","revisar","revisar","comprobar que no es un personaje de anime conocido"),
("hey-girl-you-rock","Hey Girl You Rock","Camisetas",18,AD,"","a la venta","","revisar","no tiene foto"),
("a09-navidad-rebelde-adulto","A09 Navidad rebelde · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_f2526449705a496690c74149cb624725~mv2.png","diseño a 0 €","","convertir en diseño",""),
("taza-cumpleaños","Taza cumpleaños","Tazas y botellas",13,"","b2cbaf_94ba145874b5408d80b760cc7e149cb8~mv2.jpg","a la venta","","mantener",""),
("superheroínas-gamer-1","Superheroínas gamer","Camisetas",17.5,AD,"b2cbaf_25140139faf3477f926fe5f99d9322b3~mv2.webp","a la venta","revisar","revisar","comprobar que no son heroínas de Marvel/DC"),
("pareja-nupcial-1","Pareja nupcial","Camisetas",17.5,AD,"b2cbaf_79563f07616146b6b9df383342238f78~mv2.webp","a la venta","","mantener",""),
("anime-bate-y-neón-1","Anime bate y neón","Camisetas",17.5,AD,"b2cbaf_973913a01c184bf38d3672352234a908~mv2.webp","a la venta","revisar","revisar","comprobar que no es un personaje de anime conocido"),
("a08-galleta-baterista-adulto","A08 Galleta baterista · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_f0498dc8552942b7a014f32d6c09e7b9~mv2.png","diseño a 0 €","","convertir en diseño",""),
("anime-demonio-rojo-1","Anime demonio rojo","Camisetas",17.5,AD,"b2cbaf_6900fb46d2f04b28a3d5a8bd8d39d653~mv2.webp","a la venta","revisar","revisar","comprobar que no es un personaje de anime conocido"),
("a05-salchicha-de-luces-adulto","A05 Salchicha de luces · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_c05b1dba360749eabed45e1faa845303~mv2.png","diseño a 0 €","","convertir en diseño",""),
("gato-rockero-sarcástico-1","Gato rockero sarcástico","Camisetas",17.5,AD,"b2cbaf_cbb2ea6fd85b4592986ba4c92821a5c6~mv2.webp","a la venta","","mantener",""),
("funny-face-mug","Taza cara divertida (Funny Face Mug)","Tazas y botellas",10,"","b2cbaf_da0fff9169f344218da021a0d6f68946~mv2.jpg","a la venta","","mantener","nombre en inglés: traducir"),
("samurái-lunar-1","Samurái lunar","Camisetas",17.5,AD,"b2cbaf_dd9aa4196a23440ca8a7689892959b5e~mv2.webp","a la venta","","mantener",""),
("n01-reno-de-invierno-infantil","N01 Reno de invierno · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_ba20489183b14c36bfb42b293ac6b30d~mv2.png","diseño a 0 €","","convertir en diseño",""),
("taza-banda-rock","Taza banda rock","Tazas y botellas",12,"","b2cbaf_6d26ffbf7b9a49ea999932155db5640b~mv2.jpg","a la venta","revisar","revisar","comprobar que no lleva logo de un grupo real"),
("taza-anime","Taza anime","Tazas y botellas",12,"","b2cbaf_b8c9ad18ecb749c1b6a302bf2d4c1504~mv2.png","a la venta","revisar","revisar","comprobar que no es un personaje de anime conocido"),
("a04-rock-hasta-navidad-adulto","A04 Rock hasta Navidad · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_621255937e9141219ce10ab01a314497~mv2.png","diseño a 0 €","","convertir en diseño",""),
("botella-acero-inox-tu-nombre","Botella acero inox «Tu nombre»","Tazas y botellas",13,"","b2cbaf_7c7a505b56df4281a66c19af1aa665b4~mv2.png","a la venta","","mantener",""),
("n02-corgi-de-regalo-infantil","N02 Corgi de regalo · Infantil","Navidad (diseño de camiseta)",0,"","b2cbaf_4e15344c8fac410e9d4eb62eca794387~mv2.png","diseño a 0 €","","convertir en diseño",""),
("camiseta-infantil-personalizada-navidad","Camiseta infantil personalizada — Navidad","Navidad",16.9,"elige diseño N01-N10","b2cbaf_e3a85fac564348dd8b4578ad8b7db3f9~mv2.jpg","a la venta","","mantener","producto real de los 10 diseños N"),
("camiseta-adulta-personalizada-navidad","Camiseta adulta personalizada — Navidad","Navidad",19.9,"elige diseño A01-A10","b2cbaf_8444dfd7c1c14e63a76b288a95e1320b~mv2.jpg","a la venta","","mantener","producto real de los 10 diseños A"),
("get-in-loser-1","Get In Loser","Camisetas (niño)",15.5,NI,"b2cbaf_ddd923d97ec84e98a8e978f8e027de76~mv2.webp","a la venta","revisar","revisar","frase de la película «Chicas malas»: comprobar el dibujo"),
("one-piece-dinámico-1","One Piece dinámico","Camisetas",17.5,AD,"b2cbaf_ff2087efceec46f896e35065bf976f05~mv2.webp","a la venta","SÍ (One Piece)","retirar","marca y personaje ajeno"),
("botella-acero-inox-beach-hair","Botella acero inox Beach Hair","Tazas y botellas",13,"","b2cbaf_077ec8c08d94449498dd108db4c73ce1~mv2.jpg","a la venta","","mantener",""),
("calcetines-graciosos","Calcetines graciosos","Calcetines",10,"","b2cbaf_d198e55beb45403ca9d3fe2b77a7fd2d~mv2.png","a la venta","","mantener",""),
("love-gamer-neón","LOVE gamer neón","Camisetas",17.5,AD,"b2cbaf_5567d75783ff45c383a544ae6344a2a9~mv2.webp","a la venta","","mantener","misma foto que «LOVE gamer»"),
("calcetines-planetarios","Calcetines planetarios","Calcetines",10,"","b2cbaf_09c48d5ca13b4569b6a0fad8b660b021~mv2.png","a la venta","","mantener",""),
("taza-con-mi-nombre-y-algo-más","Taza con mi nombre y algo más","Tazas y botellas",12,"","b2cbaf_97fe22bb954b4aa2a292498b97fdd8cd~mv2.jpg","a la venta","","mantener",""),
("primer-plano-de-perro-1","Primer plano de perro","Camisetas",17.5,AD,"b2cbaf_6ea99e024d03437cb0ac130bc9408813~mv2.webp","a la venta","","mantener",""),
("no-sabía-qué-ponerme-1","No sabía qué ponerme","Camisetas",17.5,AD,"b2cbaf_d5b87993c0ba45b6a069b0d484865833~mv2.webp","a la venta","","mantener",""),
("a03-santa-rock-adulto","A03 Santa Rock · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_b27b21eb7b954dad9845da04700dbb2e~mv2.png","diseño a 0 €","","convertir en diseño",""),
("a02-espíritu-travieso-adulto","A02 Espíritu travieso · Adulto","Navidad (diseño de camiseta)",0,"","b2cbaf_ef108beb7e6d42b3be17f4bf643dacca~mv2.png","diseño a 0 €","","convertir en diseño",""),
("taza-personalizada-de-navidad-1","Taza personalizada de Navidad","Navidad",None,"","","agotado","","revisar","sin foto ni precio; agotado"),
("taza-mickey","Taza Mickey","Tazas y botellas",10,"","b2cbaf_33d4868c03354684b40c60a7632637ea~mv2.jpg","a la venta","SÍ (Disney/Mickey)","retirar","marca y personaje ajeno"),
("álbum-fotos-personalizado","Álbum de fotos personalizado","Hogar",45,"","b2cbaf_39ac77ece77047609fd44cf4a9f4bbc7~mv2.jpg","sin página de línea","","mantener","precio del carrusel"),
("taza-vibrante-para-la-mejor-abuela","Taza para la mejor abuela","Tazas y botellas",10,"","b2cbaf_0332eec182a04dc0b1f669c6b9646c67~mv2.jpg","a la venta","","mantener",""),
("taza-san-valentin","Taza San Valentín","Tazas y botellas",13,"","b2cbaf_54a5ccde777046f58e121399ea9b3a83~mv2.png","a la venta","","mantener",""),
("taza-to-school","Taza To School","Tazas y botellas",10,"","b2cbaf_940cf4478fa2407d892c98a8d0da8b97~mv2.jpg","a la venta","","mantener","nombre en inglés: traducir"),
("taza-serie-favorita","Taza serie favorita","Tazas y botellas",12,"","b2cbaf_ff5a93ec13554814bd7617adec9c9c4a~mv2.jpg","a la venta","revisar","revisar","comprobar que no lleva logo o personajes de una serie real"),
("taza-minie","Taza Minnie","Tazas y botellas",10,"","b2cbaf_9071d83933c945628c3bbb411de2272d~mv2.jpg","a la venta","SÍ (Disney/Minnie)","retirar","marca y personaje ajeno"),
("taza-recuerdo-nuestra-boda","Taza recuerdo de nuestra boda","Tazas y botellas",13,"","b2cbaf_c6880ed9669c4221b5d296c16c718947~mv2.jpg","a la venta","","mantener",""),
("taza-hojas-otoño","Taza hojas de otoño","Tazas y botellas",10,"","b2cbaf_39e4c1272ca441eca687b8bd9c36efdb~mv2.jpg","a la venta","","mantener",""),
("teclado-arcoíris-1","Teclado arcoíris","Camisetas",17.5,AD,"b2cbaf_5714a0b263314c5790c0c261245b2ce5~mv2.webp","a la venta","","mantener",""),
("taza-ositos-cariñositos","Taza Osos Amorosos","Tazas y botellas",10,"","b2cbaf_ce4c5d730af04be38e335f2e645b760d~mv2.jpg","a la venta","SÍ (Osos Amorosos / Care Bears)","retirar","marca y personajes ajenos"),
]

assert len(R) == 112, len(R)

# Revisión visual de las fotos (7-dic-2026, comprobado mirando cada imagen): marca, acción y nota
REVISION = {
    "mi-banda-favorita": ("SÍ (The Beatles)", "retirar", "taza con el logo de The Beatles"),
    "taza-banda-rock": ("SÍ (KISS)", "retirar", "taza con el logo de KISS"),
    "taza-bebida-favorita": ("SÍ (parodia de Coca-Cola)", "retirar", "imita la lata de Coca-Cola"),
    "superheroínas-gamer-1": ("SÍ (Las Supernenas)", "retirar", "personajes de Las Supernenas"),
    "pixel-gamer-niño-1": ("SÍ (Super Mario)", "retirar", "dibujo de Mario"),
    "minimal-montaña-1": ("SÍ (Super Mario)", "retirar", "la foto es la camiseta de Mario «Superkid», no una montaña"),
    "taza-serie-favorita": ("SÍ (Breaking Bad / Los Simpson)", "retirar", "personajes de Breaking Bad dibujados como Los Simpson"),
    "taza-anime": ("SÍ (One Punch Man)", "retirar", "lleva el título One Punch Man"),
    "a02-espíritu-travieso-adulto": ("SÍ (parecido al Grinch)", "retirar", "criatura verde con gorro de Papá Noel: imita al Grinch"),
    "n09-pequeño-travieso-infantil": ("SÍ (parecido al Grinch)", "retirar", "Grinch bebé"),
    "silueta-anime-1": ("", "mantener", "silueta con bate genérica, sin personaje reconocible"),
    "anime-colorido-1": ("", "mantener", "chica anime genérica"),
    "anime-bate-y-neón-1": ("", "mantener", "silueta con bate genérica"),
    "anime-demonio-rojo-1": ("revisar", "revisar", "demonio de pelo blanco: parece genérico, que lo confirme Juan"),
    "get-in-loser-1": ("revisar", "revisar", "frase de «Chicas malas» con un ovni: riesgo bajo, que lo decida Juan"),
    "gato-lunar-1": ("", "mantener", "OJO: la foto es la de «Stay Wild Moon Child»; falta la foto buena"),
}
R = [(u, n, l, p, o, f, e, *REVISION[u]) if u in REVISION else (u, n, l, p, o, f, e, m, a, no)
     for (u, n, l, p, o, f, e, m, a, no) in R]
base = pathlib.Path(__file__).parent
with open(base / "productos.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["url_actual", "nombre", "linea", "precio_eur_iva_incl", "opciones", "fotos_wix", "estado_hoy",
                "marca_ajena", "accion_propuesta", "nota"])
    for r in R:
        url, nom, lin, pr, op, fo, es, ma, ac, no = r
        precio = "" if pr is None else f"{pr:.2f}".replace(".", ",")
        fotos = " ".join("https://static.wixstatic.com/media/" + x for x in fo.split()) if fo else ""
        w.writerow(["/product-page/" + url, nom, lin, precio, op, fotos, es, ma, ac, no])

from collections import Counter
print("Total:", len(R))
print("Por línea:", Counter(r[2] for r in R))
print("Acción:", Counter(r[8] for r in R))

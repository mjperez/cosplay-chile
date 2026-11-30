# ZAP Scanning Report

ZAP by [Checkmarx](https://checkmarx.com/).


## Summary of Alerts

| Risk Level | Number of Alerts |
| --- | --- |
| High | 0 |
| Medium | 0 |
| Low | 1 |
| Informational | 8 |




## Insights

| Level | Reason | Site | Description | Statistic |
| --- | --- | --- | --- | --- |
| Medium | Exceeded High | http://host.docker.internal:8000 | Percentage of responses with status code 4xx | 98 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of responses with status code 2xx | 1 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with content type application/json | 100 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method DELETE | 1 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method GET | 67 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method POST | 28 % |
| Info | Informational | http://host.docker.internal:8000 | Percentage of endpoints with method PUT | 1 % |
| Info | Informational | http://host.docker.internal:8000 | Count of total endpoints | 204    |







## Alerts

| Name | Risk Level | Number of Instances |
| --- | --- | --- |
| Cross-Origin-Resource-Policy Header Missing or Invalid | Low | Systemic |
| A Client Error response code was returned by the server | Informational | 202 |
| Authentication Request Identified | Informational | 2 |
| Non-Storable Content | Informational | Systemic |
| Sec-Fetch-Dest Header is Missing | Informational | Systemic |
| Sec-Fetch-Mode Header is Missing | Informational | Systemic |
| Sec-Fetch-Site Header is Missing | Informational | Systemic |
| Sec-Fetch-User Header is Missing | Informational | Systemic |
| Storable and Cacheable Content | Informational | 3 |




## Alert Detail



### [ Cross-Origin-Resource-Policy Header Missing or Invalid ](https://www.zaproxy.org/docs/alerts/90004/)



##### Low (Medium)

### Description

Cross-Origin-Resource-Policy header is an opt-in header designed to counter side-channels attacks like Spectre. Resource should be specifically set as shareable amongst different origins.

* URL: http://host.docker.internal:8000/api/categorias
  * Node Name: `http://host.docker.internal:8000/api/categorias`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/meta
  * Node Name: `http://host.docker.internal:8000/api/meta`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/recientes%3Flimite=6
  * Node Name: `http://host.docker.internal:8000/api/temas/recientes (limite)`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``

Instances: Systemic


### Solution

Ensure that the application/web server sets the Cross-Origin-Resource-Policy header appropriately, and that it sets the Cross-Origin-Resource-Policy header to 'same-origin' for all web pages.
'same-site' is considered as less secured and should be avoided.
If resources must be shared, set the header to 'cross-origin'.
If possible, ensure that the end user uses a standards-compliant and modern web browser that supports the Cross-Origin-Resource-Policy header (https://caniuse.com/mdn-http_headers_cross-origin-resource-policy).

### Reference


* [ https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy)


#### CWE Id: [ 693 ](https://cwe.mitre.org/data/definitions/693.html)


#### WASC Id: 14

#### Source ID: 3

### [ A Client Error response code was returned by the server ](https://www.zaproxy.org/docs/alerts/100000/)



##### Informational (High)

### Description

A response code of 422 was returned by the server.
This may indicate that the application is failing to handle unexpected input correctly.
Raised by the 'Alert on HTTP Response Code Error' script

* URL: http://host.docker.internal:8000/api/favoritos/CONTENIDO/objeto_id
  * Node Name: `http://host.docker.internal:8000/api/favoritos/CONTENIDO/objeto_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/CONTENIDO/objeto_id/
  * Node Name: `http://host.docker.internal:8000/api/favoritos/CONTENIDO/objeto_id/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil
  * Node Name: `http://host.docker.internal:8000/api/perfil`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil/
  * Node Name: `http://host.docker.internal:8000/api/perfil/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000
  * Node Name: `http://host.docker.internal:8000`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/
  * Node Name: `http://host.docker.internal:8000/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/2416629335065932403
  * Node Name: `http://host.docker.internal:8000/2416629335065932403`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api
  * Node Name: `http://host.docker.internal:8000/api`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/
  * Node Name: `http://host.docker.internal:8000/api/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/5113283497072084991
  * Node Name: `http://host.docker.internal:8000/api/5113283497072084991`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/actuator/health
  * Node Name: `http://host.docker.internal:8000/api/actuator/health`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth
  * Node Name: `http://host.docker.internal:8000/api/auth`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/
  * Node Name: `http://host.docker.internal:8000/api/auth/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/3029816399671382841
  * Node Name: `http://host.docker.internal:8000/api/auth/3029816399671382841`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/me
  * Node Name: `http://host.docker.internal:8000/api/auth/me`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/me/
  * Node Name: `http://host.docker.internal:8000/api/auth/me/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda
  * Node Name: `http://host.docker.internal:8000/api/busqueda`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda%3Fq=q&tipos=&region=&categoria=&nivel=&limite=8
  * Node Name: `http://host.docker.internal:8000/api/busqueda (categoria,limite,nivel,q,region,tipos)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda/
  * Node Name: `http://host.docker.internal:8000/api/busqueda/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda/3040040628129466098
  * Node Name: `http://host.docker.internal:8000/api/busqueda/3040040628129466098`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda/sugerencias
  * Node Name: `http://host.docker.internal:8000/api/busqueda/sugerencias`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda/sugerencias%3Fq=q
  * Node Name: `http://host.docker.internal:8000/api/busqueda/sugerencias (q)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/busqueda/sugerencias/
  * Node Name: `http://host.docker.internal:8000/api/busqueda/sugerencias/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos%3Fnivel=&categoria=&tipo=&q=&pagina=1&por_pagina=12
  * Node Name: `http://host.docker.internal:8000/api/contenidos (categoria,nivel,pagina,por_pagina,q,tipo)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/7993792979797182252
  * Node Name: `http://host.docker.internal:8000/api/contenidos/7993792979797182252`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/contenido_id
  * Node Name: `http://host.docker.internal:8000/api/contenidos/contenido_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/contenido_id/
  * Node Name: `http://host.docker.internal:8000/api/contenidos/contenido_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/contenido_id/4074879589918172150
  * Node Name: `http://host.docker.internal:8000/api/contenidos/contenido_id/4074879589918172150`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/contenido_id/descargar
  * Node Name: `http://host.docker.internal:8000/api/contenidos/contenido_id/descargar`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/contenido_id/descargar/
  * Node Name: `http://host.docker.internal:8000/api/contenidos/contenido_id/descargar/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/mios
  * Node Name: `http://host.docker.internal:8000/api/contenidos/mios`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/mios/
  * Node Name: `http://host.docker.internal:8000/api/contenidos/mios/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/desafios/369098110132122987
  * Node Name: `http://host.docker.internal:8000/api/desafios/369098110132122987`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/desafios/desafio_id
  * Node Name: `http://host.docker.internal:8000/api/desafios/desafio_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/desafios/desafio_id/
  * Node Name: `http://host.docker.internal:8000/api/desafios/desafio_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/desafios/desafio_id/2148760566549438825
  * Node Name: `http://host.docker.internal:8000/api/desafios/desafio_id/2148760566549438825`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio%3Ftipo=&region=&especialidad=&tipo_producto=&alcance=&q=&pagina=1&por_pagina=12
  * Node Name: `http://host.docker.internal:8000/api/directorio (alcance,especialidad,pagina,por_pagina,q,region,tipo,tipo_producto)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/3512753426401384889
  * Node Name: `http://host.docker.internal:8000/api/directorio/3512753426401384889`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/item_id
  * Node Name: `http://host.docker.internal:8000/api/directorio/item_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/item_id/
  * Node Name: `http://host.docker.internal:8000/api/directorio/item_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/item_id/7160929341634891794
  * Node Name: `http://host.docker.internal:8000/api/directorio/item_id/7160929341634891794`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/mapa%3Ftipo=&region=&especialidad=&tipo_producto=
  * Node Name: `http://host.docker.internal:8000/api/directorio/mapa (especialidad,region,tipo,tipo_producto)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/mi-ficha
  * Node Name: `http://host.docker.internal:8000/api/directorio/mi-ficha`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/mi-ficha/
  * Node Name: `http://host.docker.internal:8000/api/directorio/mi-ficha/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos%3Fregion=&tipo=&desde=&hasta=&q=&pagina=1&por_pagina=20
  * Node Name: `http://host.docker.internal:8000/api/eventos (desde,hasta,pagina,por_pagina,q,region,tipo)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/4694451607280198375
  * Node Name: `http://host.docker.internal:8000/api/eventos/4694451607280198375`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/evento_id
  * Node Name: `http://host.docker.internal:8000/api/eventos/evento_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/evento_id/
  * Node Name: `http://host.docker.internal:8000/api/eventos/evento_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/evento_id/8113097531123893426
  * Node Name: `http://host.docker.internal:8000/api/eventos/evento_id/8113097531123893426`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugeridos
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugeridos`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugeridos/
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugeridos/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugeridos/521724009895707825
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugeridos/521724009895707825`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugeridos/mios
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugeridos/mios`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugeridos/mios/
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugeridos/mios/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos
  * Node Name: `http://host.docker.internal:8000/api/favoritos`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/
  * Node Name: `http://host.docker.internal:8000/api/favoritos/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/6662570749483202570
  * Node Name: `http://host.docker.internal:8000/api/favoritos/6662570749483202570`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/CONTENIDO
  * Node Name: `http://host.docker.internal:8000/api/favoritos/CONTENIDO`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/CONTENIDO/
  * Node Name: `http://host.docker.internal:8000/api/favoritos/CONTENIDO/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/CONTENIDO/9131454894059552968
  * Node Name: `http://host.docker.internal:8000/api/favoritos/CONTENIDO/9131454894059552968`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/ids
  * Node Name: `http://host.docker.internal:8000/api/favoritos/ids`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/ids/
  * Node Name: `http://host.docker.internal:8000/api/favoritos/ids/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/4170652070302261930
  * Node Name: `http://host.docker.internal:8000/api/foros/4170652070302261930`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug
  * Node Name: `http://host.docker.internal:8000/api/foros/slug`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/1135388534224618142
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/1135388534224618142`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/temas
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/temas`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/temas%3Fpagina=1&por_pagina=20
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/temas (pagina,por_pagina)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/temas%3Fpagina=http%253A%252F%252Fwww.google.com%252F&por_pagina=20
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/temas (pagina,por_pagina)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/temas/
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/temas/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion
  * Node Name: `http://host.docker.internal:8000/api/moderacion`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/3135099891485417660
  * Node Name: `http://host.docker.internal:8000/api/moderacion/3135099891485417660`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/auditoria
  * Node Name: `http://host.docker.internal:8000/api/moderacion/auditoria`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/auditoria%3Flimite=50
  * Node Name: `http://host.docker.internal:8000/api/moderacion/auditoria (limite)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/auditoria/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/auditoria/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos%3Festado=NUEVO
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos (estado)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/2336428509326837712
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/2336428509326837712`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/contacto_id
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/contacto_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/2259170369959187422
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/2259170369959187422`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos%3Festado=PENDIENTE
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos (estado)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/4346768502194703792
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/4346768502194703792`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/6028773368602897574
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/6028773368602897574`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/4107614653271469860
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/4107614653271469860`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/desafio_id
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/desafio_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/8188021234023540620
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/8188021234023540620`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/1968663518701083137
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/1968663518701083137`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/evento_id
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/evento_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/evento_id/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/evento_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/evento_id/274669438578327909
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/evento_id/274669438578327909`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes%3Festado=ABIERTO
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes (estado)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/1106710931793135723
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/1106710931793135723`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/reporte_id
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/reporte_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/1942316457822808841
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/1942316457822808841`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/resumen
  * Node Name: `http://host.docker.internal:8000/api/moderacion/resumen`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/resumen/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/resumen/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios%3Fq=&estado=
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios (estado,q)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/190825736637749034
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/190825736637749034`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/7652773781985097078
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/7652773781985097078`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones
  * Node Name: `http://host.docker.internal:8000/api/notificaciones`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones%3Flimite=30
  * Node Name: `http://host.docker.internal:8000/api/notificaciones (limite)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/4454119624378339154
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/4454119624378339154`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/notificacion_id
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/notificacion_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/notificacion_id/
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/notificacion_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/notificacion_id/3739331326599145683
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/notificacion_id/3739331326599145683`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil
  * Node Name: `http://host.docker.internal:8000/api/perfil`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil/
  * Node Name: `http://host.docker.internal:8000/api/perfil/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil/1655199465809090461
  * Node Name: `http://host.docker.internal:8000/api/perfil/1655199465809090461`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil/usuario_id
  * Node Name: `http://host.docker.internal:8000/api/perfil/usuario_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil/usuario_id/
  * Node Name: `http://host.docker.internal:8000/api/perfil/usuario_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas
  * Node Name: `http://host.docker.internal:8000/api/temas`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/
  * Node Name: `http://host.docker.internal:8000/api/temas/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/3439122223294279075
  * Node Name: `http://host.docker.internal:8000/api/temas/3439122223294279075`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/recientes%3Flimite=http%253A%252F%252Fwww.google.com%252F
  * Node Name: `http://host.docker.internal:8000/api/temas/recientes (limite)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/tema_id
  * Node Name: `http://host.docker.internal:8000/api/temas/tema_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/tema_id/
  * Node Name: `http://host.docker.internal:8000/api/temas/tema_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/tema_id/3141643752635371208
  * Node Name: `http://host.docker.internal:8000/api/temas/tema_id/3141643752635371208`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/archivos
  * Node Name: `http://host.docker.internal:8000/api/archivos ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/archivos/
  * Node Name: `http://host.docker.internal:8000/api/archivos/ ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/login
  * Node Name: `http://host.docker.internal:8000/api/auth/login ()({email,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/login
  * Node Name: `http://host.docker.internal:8000/api/auth/login ()({email,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/login
  * Node Name: `http://host.docker.internal:8000/api/auth/login ()({email,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `429`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/login/
  * Node Name: `http://host.docker.internal:8000/api/auth/login/ ()({email,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `429`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `409`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro/
  * Node Name: `http://host.docker.internal:8000/api/auth/registro/ ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/restablecer
  * Node Name: `http://host.docker.internal:8000/api/auth/restablecer ()({token,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/restablecer/
  * Node Name: `http://host.docker.internal:8000/api/auth/restablecer/ ()({token,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contacto
  * Node Name: `http://host.docker.internal:8000/api/contacto ()({nombre,email,tipo,asunto,mensaje})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contacto/
  * Node Name: `http://host.docker.internal:8000/api/contacto/ ()({nombre,email,tipo,asunto,mensaje})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos
  * Node Name: `http://host.docker.internal:8000/api/contenidos ()({tipo,titulo,descripcion,cuerpo,nivel,categoria_id,imagen_url,imagen_alt,video_url,pasos:[],materiales:[],entrevistado,preguntas:[],respuestas:[],enlaces:[]})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/contenidos/
  * Node Name: `http://host.docker.internal:8000/api/contenidos/ ()({tipo,titulo,descripcion,cuerpo,nivel,categoria_id,imagen_url,imagen_alt,video_url,pasos:[],materiales:[],entrevistado,preguntas:[],respuestas:[],enlaces:[]})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/desafios/desafio_id/participar
  * Node Name: `http://host.docker.internal:8000/api/desafios/desafio_id/participar ()({imagen_url,imagen_alt,credito_fotografo,credito_cosplayer,titulo,descripcion})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/desafios/desafio_id/participar/
  * Node Name: `http://host.docker.internal:8000/api/desafios/desafio_id/participar/ ()({imagen_url,imagen_alt,credito_fotografo,credito_cosplayer,titulo,descripcion})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/item_id/resenas
  * Node Name: `http://host.docker.internal:8000/api/directorio/item_id/resenas ()({calificacion,comentario})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/item_id/resenas/
  * Node Name: `http://host.docker.internal:8000/api/directorio/item_id/resenas/ ()({calificacion,comentario})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/evento_id/asistir
  * Node Name: `http://host.docker.internal:8000/api/eventos/evento_id/asistir`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/evento_id/asistir/
  * Node Name: `http://host.docker.internal:8000/api/eventos/evento_id/asistir/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugerir
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugerir ()({nombre,descripcion,tipo,fecha_inicio,fecha_fin,lugar,comuna,region,enlace_oficial,imagen_url,imagen_alt})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/eventos/sugerir/
  * Node Name: `http://host.docker.internal:8000/api/eventos/sugerir/ ()({nombre,descripcion,tipo,fecha_inicio,fecha_fin,lugar,comuna,region,enlace_oficial,imagen_url,imagen_alt})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos
  * Node Name: `http://host.docker.internal:8000/api/favoritos ()({tipo,objeto_id})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/favoritos/
  * Node Name: `http://host.docker.internal:8000/api/favoritos/ ()({tipo,objeto_id})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/temas
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/temas ()({imagen_url,imagen_alt,credito_fotografo,credito_cosplayer,titulo,contenido})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/foros/slug/temas/
  * Node Name: `http://host.docker.internal:8000/api/foros/slug/temas/ ()({imagen_url,imagen_alt,credito_fotografo,credito_cosplayer,titulo,contenido})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/atender
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/atender`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/atender/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contactos/contacto_id/atender/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/publicar
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/publicar`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/publicar/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/publicar/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/rechazar
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/rechazar ()({motivo})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/rechazar/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/contenidos/contenido_id/rechazar/ ()({motivo})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios ()({titulo,descripcion,mes,anio})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/ ()({titulo,descripcion,mes,anio})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/ganador
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/ganador ()({participacion_id})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/ganador/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/desafios/desafio_id/ganador/ ()({participacion_id})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/evento_id/aprobar
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/evento_id/aprobar`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/eventos/evento_id/aprobar/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/eventos/evento_id/aprobar/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/resolver
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/resolver ()({accion,resolucion})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/resolver/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/reportes/reporte_id/resolver/ ()({accion,resolucion})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/reactivar
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/reactivar`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/reactivar/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/reactivar/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/suspender
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/suspender ()({motivo})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/suspender/
  * Node Name: `http://host.docker.internal:8000/api/moderacion/usuarios/usuario_id/suspender/ ()({motivo})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/leer-todas
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/leer-todas`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/leer-todas/
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/leer-todas/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/notificacion_id/leer
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/notificacion_id/leer`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/notificaciones/notificacion_id/leer/
  * Node Name: `http://host.docker.internal:8000/api/notificaciones/notificacion_id/leer/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/reportes
  * Node Name: `http://host.docker.internal:8000/api/reportes ()({tipo_objeto,objeto_id,motivo,detalle})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/reportes/
  * Node Name: `http://host.docker.internal:8000/api/reportes/ ()({tipo_objeto,objeto_id,motivo,detalle})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/tema_id/respuestas
  * Node Name: `http://host.docker.internal:8000/api/temas/tema_id/respuestas ()({contenido})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/temas/tema_id/respuestas/
  * Node Name: `http://host.docker.internal:8000/api/temas/tema_id/respuestas/ ()({contenido})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/computeMetadata/v1/
  * Node Name: `http://host.docker.internal:8000/computeMetadata/v1/ ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/latest/meta-data/
  * Node Name: `http://host.docker.internal:8000/latest/meta-data/ ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/metadata/instance
  * Node Name: `http://host.docker.internal:8000/metadata/instance ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/metadata/v1
  * Node Name: `http://host.docker.internal:8000/metadata/v1 ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/opc/v1/instance/
  * Node Name: `http://host.docker.internal:8000/opc/v1/instance/ ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/opc/v2/instance/
  * Node Name: `http://host.docker.internal:8000/opc/v2/instance/ ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/openstack/latest/meta_data.json
  * Node Name: `http://host.docker.internal:8000/openstack/latest/meta_data.json ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/mi-ficha
  * Node Name: `http://host.docker.internal:8000/api/directorio/mi-ficha ()({nombre,descripcion,region,comuna,direccion,contacto,sitio_web,servicios:[],especialidades:[],precio_desde,precio_hasta,portafolio:[{url,alt}],tipos_producto:[],alcance,tienda_fisica})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/directorio/mi-ficha/
  * Node Name: `http://host.docker.internal:8000/api/directorio/mi-ficha/ ()({nombre,descripcion,region,comuna,direccion,contacto,sitio_web,servicios:[],especialidades:[],precio_desde,precio_hasta,portafolio:[{url,alt}],tipos_producto:[],alcance,tienda_fisica})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil
  * Node Name: `http://host.docker.internal:8000/api/perfil ()({nombre,tipo_perfil,biografia,region,redes_sociales:[{red,url}],portafolio:[{url,alt}],especialidad,disponibilidad,avatar_url,perfil_publico})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/perfil/
  * Node Name: `http://host.docker.internal:8000/api/perfil/ ()({nombre,tipo_perfil,biografia,region,redes_sociales:[{red,url}],portafolio:[{url,alt}],especialidad,disponibilidad,avatar_url,perfil_publico})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``


Instances: 202

### Solution



### Reference



#### CWE Id: [ 388 ](https://cwe.mitre.org/data/definitions/388.html)


#### WASC Id: 20

#### Source ID: 4

### [ Authentication Request Identified ](https://www.zaproxy.org/docs/alerts/10111/)



##### Informational (High)

### Description

The given request has been identified as an authentication request. The 'Other Info' field contains a set of key=value lines which identify any relevant fields. If the request is in a context which has an Authentication Method set to "Auto-Detect" then this rule will change the authentication to match the request identified.

* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: `email`
  * Attack: ``
  * Evidence: `password`
  * Other Info: `userParam=email
userValue=zaproxy@example.com
passwordParam=password`
* URL: http://host.docker.internal:8000/api/auth/login
  * Node Name: `http://host.docker.internal:8000/api/auth/login ()({email,password})`
  * Method: `POST`
  * Parameter: `email`
  * Attack: ``
  * Evidence: `password`
  * Other Info: `userParam=email
userValue=zaproxy@example.com
passwordParam=password`


Instances: 2

### Solution

This is an informational alert rather than a vulnerability and so there is nothing to fix.

### Reference


* [ https://www.zaproxy.org/docs/desktop/addons/authentication-helper/auth-req-id/ ](https://www.zaproxy.org/docs/desktop/addons/authentication-helper/auth-req-id/)



#### Source ID: 3

### [ Non-Storable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are not storable by caching components such as proxy servers. If the response does not contain sensitive, personal or user-specific information, it may benefit from being stored and cached, to improve performance.

* URL: http://host.docker.internal:8000/api/perfil/usuario_id
  * Node Name: `http://host.docker.internal:8000/api/perfil/usuario_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/archivos
  * Node Name: `http://host.docker.internal:8000/api/archivos ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `401`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/login
  * Node Name: `http://host.docker.internal:8000/api/auth/login ()({email,password})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `429`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `202`
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``

Instances: Systemic


### Solution

The content may be marked as storable by ensuring that the following conditions are satisfied:
The request method must be understood by the cache and defined as being cacheable ("GET", "HEAD", and "POST" are currently defined as cacheable)
The response status code must be understood by the cache (one of the 1XX, 2XX, 3XX, 4XX, or 5XX response classes are generally understood)
The "no-store" cache directive must not appear in the request or response header fields
For caching by "shared" caches such as "proxy" caches, the "private" response directive must not appear in the response
For caching by "shared" caches such as "proxy" caches, the "Authorization" header field must not appear in the request, unless the response explicitly allows it (using one of the "must-revalidate", "public", or "s-maxage" Cache-Control response directives)
In addition to the conditions above, at least one of the following conditions must also be satisfied by the response:
It must contain an "Expires" header field
It must contain a "max-age" response directive
For "shared" caches such as "proxy" caches, it must contain a "s-maxage" response directive
It must contain a "Cache Control Extension" that allows it to be cached
It must have a status code that is defined as cacheable by default (200, 203, 204, 206, 300, 301, 404, 405, 410, 414, 501).

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3

### [ Sec-Fetch-Dest Header is Missing ](https://www.zaproxy.org/docs/alerts/90005/)



##### Informational (High)

### Description

Specifies how and where the data would be used. For instance, if the value is audio, then the requested resource must be audio data and not any other type of resource.

* URL: http://host.docker.internal:8000/api/perfil/usuario_id
  * Node Name: `http://host.docker.internal:8000/api/perfil/usuario_id`
  * Method: `GET`
  * Parameter: `Sec-Fetch-Dest`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: `Sec-Fetch-Dest`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/archivos
  * Node Name: `http://host.docker.internal:8000/api/archivos ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Dest`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Dest`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Dest`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``

Instances: Systemic


### Solution

Ensure that Sec-Fetch-Dest header is included in request headers.

### Reference


* [ https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest)


#### CWE Id: [ 352 ](https://cwe.mitre.org/data/definitions/352.html)


#### WASC Id: 9

#### Source ID: 3

### [ Sec-Fetch-Mode Header is Missing ](https://www.zaproxy.org/docs/alerts/90005/)



##### Informational (High)

### Description

Allows to differentiate between requests for navigating between HTML pages and requests for loading resources like images, audio etc.

* URL: http://host.docker.internal:8000/api/perfil/usuario_id
  * Node Name: `http://host.docker.internal:8000/api/perfil/usuario_id`
  * Method: `GET`
  * Parameter: `Sec-Fetch-Mode`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: `Sec-Fetch-Mode`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/archivos
  * Node Name: `http://host.docker.internal:8000/api/archivos ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Mode`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Mode`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Mode`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``

Instances: Systemic


### Solution

Ensure that Sec-Fetch-Mode header is included in request headers.

### Reference


* [ https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Mode ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Mode)


#### CWE Id: [ 352 ](https://cwe.mitre.org/data/definitions/352.html)


#### WASC Id: 9

#### Source ID: 3

### [ Sec-Fetch-Site Header is Missing ](https://www.zaproxy.org/docs/alerts/90005/)



##### Informational (High)

### Description

Specifies the relationship between request initiator's origin and target's origin.

* URL: http://host.docker.internal:8000/api/perfil/usuario_id
  * Node Name: `http://host.docker.internal:8000/api/perfil/usuario_id`
  * Method: `GET`
  * Parameter: `Sec-Fetch-Site`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: `Sec-Fetch-Site`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/archivos
  * Node Name: `http://host.docker.internal:8000/api/archivos ()(multipart:archivo)`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Site`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Site`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-Site`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``

Instances: Systemic


### Solution

Ensure that Sec-Fetch-Site header is included in request headers.

### Reference


* [ https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site)


#### CWE Id: [ 352 ](https://cwe.mitre.org/data/definitions/352.html)


#### WASC Id: 9

#### Source ID: 3

### [ Sec-Fetch-User Header is Missing ](https://www.zaproxy.org/docs/alerts/90005/)



##### Informational (High)

### Description

Specifies if a navigation request was initiated by a user.

* URL: http://host.docker.internal:8000/api/perfil
  * Node Name: `http://host.docker.internal:8000/api/perfil`
  * Method: `DELETE`
  * Parameter: `Sec-Fetch-User`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: `Sec-Fetch-User`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/login
  * Node Name: `http://host.docker.internal:8000/api/auth/login ()({email,password})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-User`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/recuperar
  * Node Name: `http://host.docker.internal:8000/api/auth/recuperar ()({email})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-User`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://host.docker.internal:8000/api/auth/registro
  * Node Name: `http://host.docker.internal:8000/api/auth/registro ()({nombre,email,password,tipo_perfil,region,perfil_publico,acepta_privacidad})`
  * Method: `POST`
  * Parameter: `Sec-Fetch-User`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``

Instances: Systemic


### Solution

Ensure that Sec-Fetch-User header is included in user initiated requests.

### Reference


* [ https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-User ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-User)


#### CWE Id: [ 352 ](https://cwe.mitre.org/data/definitions/352.html)


#### WASC Id: 9

#### Source ID: 3

### [ Storable and Cacheable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are storable by caching components such as proxy servers, and may be retrieved directly from the cache, rather than from the origin server by the caching servers, in response to similar requests from other users. If the response data is sensitive, personal or user-specific, this may result in sensitive information being leaked. In some cases, this may even result in a user gaining complete control of the session of another user, depending on the configuration of the caching components in use in their environment. This is primarily an issue where "shared" caching servers such as "proxy" caches are configured on the local network. This configuration is typically found in corporate or educational environments, for instance.

* URL: http://host.docker.internal:8000/api/categorias
  * Node Name: `http://host.docker.internal:8000/api/categorias`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8000/api/meta
  * Node Name: `http://host.docker.internal:8000/api/meta`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8000/openapi.json
  * Node Name: `http://host.docker.internal:8000/openapi.json`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`


Instances: 3

### Solution

Validate that the response does not contain sensitive, personal or user-specific information. If it does, consider the use of the following HTTP response headers, to limit, or prevent the content being stored and retrieved from the cache by another user:
Cache-Control: no-cache, no-store, must-revalidate, private
Pragma: no-cache
Expires: 0
This configuration directs both HTTP 1.0 and HTTP 1.1 compliant caching servers to not store the response, and to not retrieve the response (without validation) from the cache, in response to a similar request.

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3



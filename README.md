# Folding (eventually) e-reader

I am aiming to make a DS-style folding clamshell e-reader. For the proof of concept it will not fold and will be quite bulky, but this will show that the design works and still be a functional e-reader, to find out for example the battery life and display readability is (does an e-reader this small even work). It's not perfect but will be a working prototype! Currently the PCB has additional room and routes so that you can add extra components and make it dual-screen with the folding design (forwards compatibility?!) but the code isn't finished for that yet.

![zine with details about project](<docs/zine.png>)

# BOM
- [1.2Ah/1200mAh LiPo battery with integrated protection circuit (£3.73)](https://www.aliexpress.com/item/1005006849465313.html)
- [1.54in e-ink display (£5.18)](https://www.aliexpress.com/item/1005006291142235.html)
- [Seeed Studio Xiao ESP32-C6 (£6)](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C6-p-5884.html)
- Buttons (add part link)
- Other PCB parts, multiplexer?
- PCB (design files included, custom manufacture)
- 3D printed case (2 parts, custom manufacture)
- [female 2.54mm through hole pin header (1 row of 8 pins) (£2)](https://www.aliexpress.com/item/1005012299001872.html)
- [MCP23017-E/SP pin multiplexer](https://www.digikey.co.uk/en/products/detail/microchip-technology/MCP23017-E-SP/894272) - use other MCP23017x-x-SP parts for better availability
- [JST PH 2.0mm straight pin (used as battery connector)](https://www.aliexpress.com/item/1005008970428474.html) - pretty much all types of these work

Estimated total cost: £18 + PCB

## Parts needed for dual screen
- another identical screen
- different 3D printed case

- another 1x8 female pin header, included in first order
![schematic](docs/schematic.png)
Remove pin multiplexer and expansion pins to make single-display version.
# Unfinished tasks
- make new schematic and PCB for proof of concept 

Source files for 3D: https://cad.onshape.com/documents/8ba1e0f6a494874bef685ff2/w/228160b4922d9c238b310ee1/e/9fa49356210bb9d8d4151947?renderMode=0&uiState=6a823ce4c0100ce23e8c6fab
# Folding (eventually) e-reader

I am aiming to make a miniature DS-style folding clamshell e-reader, because I think it would be really awesome to constantly have access to my e-books on my keychain, and have a little device doing it that would have very long battery life. For the proof of concept it will not fold and will be quite bulky, but this will show that the design works and still be a functional e-reader, to find out for example the battery life and display readability is (does an e-reader this small even work). It's not perfect but will be a working prototype! Currently the PCB has additional room and routes so that you can add extra components and make it dual-screen with the folding design (forwards compatibility?!) but the code isn't finished for that yet.

![zine with details about project](<docs/zine.png>)

# BOM (also at bom.csv)
- [1.2Ah/1200mAh LiPo battery with integrated protection circuit (£3.73)](https://www.aliexpress.com/item/1005006849465313.html)
- [1.54in e-ink display (£5.18)](https://www.aliexpress.com/item/1005006291142235.html)
- [Seeed Studio Xiao ESP32-C6 (£6)](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C6-p-5884.html)
- [Buttons 8mm height, 5 needed](https://www.aliexpress.com/item/1005004948702743.html)
- PCB (design files included, custom manufacture)
- 3D printed case (2 parts, custom manufacture)
- [female 2.54mm through hole pin header (1 row of 8 pins) (£2)](https://www.aliexpress.com/item/1005012299001872.html)
- [MCP23017-E/SP pin multiplexer](https://www.digikey.co.uk/en/products/detail/microchip-technology/MCP23017-E-SP/894272) - use other MCP23017x-x-SP parts for better availability
- [JST PH 2.0mm straight pin (used as battery connector)](https://www.aliexpress.com/item/1005008970428474.html) - pretty much all types of these work
- Passives: 1206 resistors and caps (1x 22uF, 2x 100nF 10uF 4.7kΩ 220kΩ) - just best to buy a box/book with various resistors and capacitors but [here they are](design/production/passives-bom.csv), from JLCPCB. other parts compatible. Purchased from LCSC
- [8x8mm M3 screws with nuts](https://www.aliexpress.com/item/1005005377559662.html), to hold display and PCB in place.
- [female-to-female dupont connectors, min 8](https://www.lcsc.com/product-detail/C368924.html)
Estimated total cost: £25 + PCB
This is the complete BOM, you can access the BOM for the PCB only [here](kicad/folding-ereader/pcb-bom.csv), useful for getting PCB assembly. 
## Parts needed for dual screen
- another identical screen
- different 3D printed case
- J2 horizontal molex connector - this is **not included in BOM** since it is not used in the single-screen version.

- another 1x8 female pin header, included in first order
![schematic](docs/schematic.png)
![PCB design](docs/pcb.png)
![alt text](docs/cad.png)

# Instructions
- get the PCB manufactured, using the gerber.zip file in design/production. also, get the 3D model printed, in design/production - both parts needed to be printed.
- solder all parts to PCB in their correct positions. I would suggest starting with passives since they all look very similar and could get into the wrong place otherwise.
- screw the PCB into the base of the case, using all 4 screws and nuts to secure on the bottom. you can use [this HTML file](design/production/pcb-view.html) to view all parts, and even check them off as you place them on the PCB.
- use the female-to-female connectors to connect the display to the pin header labeled display, note VCC/3V3 is at the top of the PCB and bottom of the display, align wires accordingly.
- screw the display into the top piece of the case.
- connect the ESP32 to your PC by USB, you may need to use the BOOT button on the board. flash circuitpython using esptool in Thonny or another tool, but I have found it straightforward with thonny. Install main.py onto the ESP32, make a directory called 'books' on the ESP32, and use the book_handler on your own computer to compile books into many txts, ready to be added to the books directory.
- once it is working, install the battery by aligning the connector and simply plugging it in.
- make sure the screen is on before snapping on the case lid, since it is difficult to remove.
- and you're done! keep it away from water since the case is very not waterproof.


Source files for 3D: https://cad.onshape.com/documents/8ba1e0f6a494874bef685ff2/w/228160b4922d9c238b310ee1/e/9fa49356210bb9d8d4151947?renderMode=0&uiState=6a823ce4c0100ce23e8c6fab
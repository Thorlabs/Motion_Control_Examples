# MotionControl_Examples
Software examples for Thorlabs'  range of motion control products 

https://www.thorlabs.com/motion-control

**Benchtop Controllers**

UMC1, UMC2, UMC3, BBD101, BBD102, BBD103, BBD201, BBD202, BBD203, BBD301, BBD202, BBD203,
BPC101, BPC103, BPC201, BPC203, BPC301, BPC303, PDXC2, PDXC3, UDXC,   
BDC101, BDC103, M30X, M30XY, MTRS,
BNT001,
PPC001, PPC102,
BSC101, BSC102, BSC103, BSC201, BSC202, BSC203,
BVC101

**Integrated Stages**

GNM, K10CR1, LTS150, LTS300, L490MZ, MLJ050, MLJ150,
MPC220, MPC320,
MFF101

**Modular Rack**

MMR601

**K-Cubes**

KBD101, KVC101,
KDC101,
KIM001, KIM101,
KPA101,
KSC101,
KST101,
KSG101,
KPZ101,
KPC101,
KNA101

**T-Cubes**

TTC001,
TSG001,
TST001, TST101,
TSC001,
TPA101, TQD001,
TPZ001,
TNA001,
TLS001,
TLD001,
TIM101,
TBD001,
TDC001,
TPA101, TQD001

**Elliptecs**

ELL6, ELL9, ELL12, ELL14, ELL17, ELL18, ELL20

## How to Find an Example for Your Device in Your Chosen Language

Examples for individual devices or device groups can be found in their own individual subfolders with the "Devices" folder. Each device has at least one example written in one of five programming languages (C#, C++, Python, Matlab and Labview), each in their own subfolder. Directions on using specific examples are given within the folders.

## Requirements

Most examples, including those for Benchtop Controllers, Integrated Stages, Modular Rack, K-Cubes, and T-Cubes, use the libraries provided with Thorlabs' Kinesis or the newer XA software. Both software packages can be found [here](https://www.thorlabs.com/software_pages/ViewSoftwarePage.cfm?Code=Motion_Control&viewtab=0). 
Examples for Elliptec Series devices use the libraries included with the Elliptec software, which is available [here](https://www.thorlabs.com/software-pages/ell?tabName=Application).
DLLs are not provided by this repository in order to save space and ensure that the latest or most appropriate versions of the DLLs are used with your application.

Additionally, Thorlabs currently only provides DLLs for Windows.  For Linux operating systems, it is currently necessary to communicate with devices using serial commands via the FTDI chip present in all MotionControl devices. The FTDI drivers can be found [here](https://ftdichip.com/drivers/d2xx-drivers/). XA can be provided for Linux upon request.

### C\# and C++ Soft Requirements

Guides written for these examples are written with Microsoft's Visual Studio in mind, which can be downloaded [here](https://visualstudio.microsoft.com/).
Other IDEs can be used, but instructions are not provided in this repository.

### LabVIEW Requirements

The LabVIEW examples call .NET Framework DLLs. LabVIEW 2012 is the earliest version verified to work with these examples. Compatibility issues may occur when using earlier versions of LabVIEW.

### MATLAB Requirements

The MATLAB examples use .NET Framework or native C DLLs provided with Kinesis, XA, or Elliptec software. MATLAB R2009a or later is required to support calls to .NET Framework DLLs.

### Python Requirements

Python examples make use of the pythonNET and cTypes modules. If pythonNET is not installed already, it can be using the command

```
pip install pythonnet
```
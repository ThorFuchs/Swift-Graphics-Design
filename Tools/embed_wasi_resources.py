#!/usr/bin/env python3
"""Materialize/check WASI delivery carrier from canonical, unchanged JSON bytes."""
import argparse, base64, pathlib
root=pathlib.Path(__file__).resolve().parents[1]
src=root/"Sources/GraphicsDesign"
names=["foundation.tokens","fonts","palettes","tile-catalog.rhoe-v2","tile-index","gradients.tokens","paint-presets"]
parser=argparse.ArgumentParser()
parser.add_argument("--check",action="store_true")
args=parser.parse_args()
out="// SPDX-License-Identifier: Apache-2.0\n// Generated from original Resources by Tools/embed_wasi_resources.py; do not edit.\n#if os(WASI)\nimport Foundation\n\nenum WASIEmbeddedResources {\n    static func data(_ name:String) throws -> Data {\n        let encoded:String\n        switch name {\n"
total=0
for name in names:
    b=(src/"Resources"/(name+".json")).read_bytes()
    total+=len(b)
    enc=base64.b64encode(b).decode("ascii")
    out+='        case "'+name+'":\n            encoded = [\n'+",\n".join('                "'+enc[i:i+4096]+'"' for i in range(0,len(enc),4096))+'\n            ].joined()\n'
out+='''        default: throw DesignError.missingResource(name)
        }
        guard let data=Data(base64Encoded:encoded) else { throw DesignError.invalidToken(name) }
        return data
    }
}
#endif
'''
target=src/"WASIEmbeddedResources.swift"
if args.check:
    assert target.read_bytes()==out.encode("utf-8"),"generated resource carrier drift"
else:
    target.write_bytes(out.encode("utf-8"))
print(f"GD_WASI_RESOURCE_BYTES_PASS files={len(names)} bytes={total}")

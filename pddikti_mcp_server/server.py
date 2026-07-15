"""
PDDIKTI MCP Server — akses data pendidikan tinggi Indonesia.
FastMCP version.
"""
import json
import httpx
from fastmcp import FastMCP

mcp = FastMCP("pddikti")
BASE = "https://api-pddikti.vercel.app/api"

@mcp.tool()
async def pddikti_search_pt(query: str) -> str:
    """Cari data perguruan tinggi berdasarkan nama atau kata kunci"""
    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.get(f"{BASE}/search/pt", params={"query": query})
        return json.dumps(r.json(), indent=2, ensure_ascii=False)

@mcp.tool()
async def pddikti_search_dosen(query: str, limit: int = 10) -> str:
    """Cari data dosen berdasarkan nama atau NIDN"""
    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.get(f"{BASE}/search/dosen", params={"query": query, "limit": limit})
        return json.dumps(r.json(), indent=2, ensure_ascii=False)

@mcp.tool()
async def pddikti_search_prodi(query: str) -> str:
    """Cari program studi berdasarkan nama atau kata kunci"""
    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.get(f"{BASE}/search/prodi", params={"query": query})
        return json.dumps(r.json(), indent=2, ensure_ascii=False)

@mcp.tool()
async def pddikti_search_mahasiswa(query: str, limit: int = 10) -> str:
    """Cari data mahasiswa berdasarkan nama atau NIM"""
    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.get(f"{BASE}/search/mahasiswa", params={"query": query, "limit": limit})
        return json.dumps(r.json(), indent=2, ensure_ascii=False)

@mcp.tool()
async def pddikti_detail_pt(kode_pt: str) -> str:
    """Detail perguruan tinggi berdasarkan kode PT"""
    async with httpx.AsyncClient(timeout=30) as c:
        r = await c.get(f"{BASE}/pt/{kode_pt}")
        return json.dumps(r.json(), indent=2, ensure_ascii=False)

def main():
    mcp.run()

if __name__ == "__main__":
    main()

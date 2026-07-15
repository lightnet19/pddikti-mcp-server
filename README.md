# PDDIKTI MCP Server

MCP server untuk mengakses data pendidikan tinggi Indonesia (PDDIKTI).
Cari perguruan tinggi, dosen, program studi, dan mahasiswa.

## Fitur
- 🔍 Cari perguruan tinggi
- 👨‍🏫 Cari dosen berdasarkan nama/NIDN
- 📚 Cari program studi
- 🎓 Cari mahasiswa
- 🏛️ Detail perguruan tinggi

## Instalasi

```bash
pip install pddikti-mcp-server
```

## Konfigurasi MCP (Claude Desktop / Hermes)

```json
{
  "mcpServers": {
    "pddikti": {
      "command": "python3",
      "args": ["-m", "pddikti_mcp_server"]
    }
  }
}
```

## Tools

| Tool | Deskripsi |
|------|-----------|
| `pddikti_search_pt` | Cari perguruan tinggi |
| `pddikti_search_dosen` | Cari dosen |
| `pddikti_search_prodi` | Cari prodi |
| `pddikti_search_mahasiswa` | Cari mahasiswa |
| `pddikti_detail_pt` | Detail PT |

## API Sumber
https://api-pddikti.vercel.app/api — by ridwaanhall

## Lisensi
MIT

import { useState, useRef } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { useSearchParams } from "react-router-dom";
import { Plus, Upload, Download, Search } from "lucide-react";
import { equipamentos as api, produtos } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Badge from "../../components/ui/Badge";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import styles from "./Equipamentos.module.css";

const STATUS_OPTIONS = ["estoque", "demonstracao", "contrato", "locacao", "manutencao", "reservado", "backup", "baixado"];
const PROPRIETARIO_OPTIONS = ["quebeck", "cliente", "fornecedor"];

export default function Equipamentos() {
  const [searchParams] = useSearchParams();
  const statusFilter = searchParams.get("status") ?? undefined;
  const qc = useQueryClient();
  const fileRef = useRef<HTMLInputElement>(null);
  const [search, setSearch] = useState("");
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({
    queryKey: ["equipamentos", statusFilter],
    queryFn: () => api.list(statusFilter ? { status: statusFilter } : undefined),
  });

  const { data: prodList = [] } = useQuery({ queryKey: ["produtos"], queryFn: produtos.list });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.update(editing.id, d) : api.create(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["equipamentos"] }); closeModal(); },
  });

  const deleteMut = useMutation({
    mutationFn: (id: number) => api.delete(id),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["equipamentos"] }),
  });

  const importMut = useMutation({
    mutationFn: (file: File) => api.importarCsv(file),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["equipamentos"] }),
  });

  function openModal(row?: any) {
    setEditing(row ?? null);
    setForm(row ? { ...row } : { proprietario_tipo: "quebeck", status: "estoque" });
    setModalOpen(true);
  }

  function closeModal() { setModalOpen(false); setEditing(null); setForm({}); }

  function handleSave(e: React.FormEvent) {
    e.preventDefault();
    saveMut.mutate(form);
  }

  async function handleDownloadTemplate() {
    const blob = await api.templateCsv();
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = "template_equipamentos.csv"; a.click();
    URL.revokeObjectURL(url);
  }

  const filtered = data.filter((e: any) => {
    const q = search.toLowerCase();
    return !q || (e.serial_number?.toLowerCase().includes(q) || e.patrimonio?.toLowerCase().includes(q));
  });

  const columns = [
    { header: "ID", accessor: "id" as const, width: "60px" },
    { header: "Produto ID", accessor: "produto_id" as const },
    { header: "Serial", accessor: (r: any) => r.serial_number ?? "—" },
    { header: "Patrimônio", accessor: (r: any) => r.patrimonio ?? "—" },
    { header: "Proprietário", accessor: (r: any) => r.proprietario_tipo },
    { header: "Status", accessor: (r: any) => <Badge label={r.status} /> },
    {
      header: "Ações",
      accessor: (r: any) => (
        <div style={{ display: "flex", gap: 6 }}>
          <Button size="sm" variant="secondary" onClick={() => openModal(r)}>Editar</Button>
          <Button size="sm" variant="danger" onClick={() => deleteMut.mutate(r.id)}>Excluir</Button>
        </div>
      ),
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <div>
          <h1>Equipamentos</h1>
          {statusFilter && <p className={styles.filterNote}>Filtrando por: {statusFilter}</p>}
        </div>
        <div className={styles.actions}>
          <Button variant="secondary" size="sm" onClick={handleDownloadTemplate}>
            <Download size={14} /> Template CSV
          </Button>
          <Button variant="secondary" size="sm" onClick={() => fileRef.current?.click()}>
            <Upload size={14} /> Importar CSV
          </Button>
          <Button size="sm" onClick={() => openModal()}>
            <Plus size={14} /> Novo
          </Button>
          <input ref={fileRef} type="file" accept=".csv" hidden onChange={(e) => { const f = e.target.files?.[0]; if (f) importMut.mutate(f); }} />
        </div>
      </div>

      <div className={styles.toolbar}>
        <div className={styles.searchBox}>
          <Search size={14} />
          <input placeholder="Buscar por serial ou patrimônio..." value={search} onChange={(e) => setSearch(e.target.value)} />
        </div>
      </div>

      <div style={{ background: "#fff", borderRadius: 8, boxShadow: "var(--shadow)", border: "1px solid var(--color-border)" }}>
        <Table columns={columns as any} data={filtered} keyField="id" loading={isLoading} />
      </div>

      <Modal open={modalOpen} onClose={closeModal} title={editing ? "Editar Equipamento" : "Novo Equipamento"} size="lg">
        <form onSubmit={handleSave} className={styles.form}>
          <div className={styles.grid2}>
            <div className={styles.field}>
              <label>Produto *</label>
              <select value={form.produto_id ?? ""} onChange={(e) => setForm({ ...form, produto_id: +e.target.value })} required>
                <option value="">Selecione...</option>
                {prodList.map((p: any) => <option key={p.id} value={p.id}>{p.part_number} — {p.descricao}</option>)}
              </select>
            </div>
            <Input label="Serial Number" value={form.serial_number ?? ""} onChange={(e) => setForm({ ...form, serial_number: e.target.value })} />
            <Input label="Patrimônio" value={form.patrimonio ?? ""} onChange={(e) => setForm({ ...form, patrimonio: e.target.value })} />
            <Input label="RFID Tag" value={form.rfid_tag ?? ""} onChange={(e) => setForm({ ...form, rfid_tag: e.target.value })} />
            <div className={styles.field}>
              <label>Proprietário *</label>
              <select value={form.proprietario_tipo ?? "quebeck"} onChange={(e) => setForm({ ...form, proprietario_tipo: e.target.value })} required>
                {PROPRIETARIO_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Status *</label>
              <select value={form.status ?? "estoque"} onChange={(e) => setForm({ ...form, status: e.target.value })} required>
                {STATUS_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
              </select>
            </div>
            <Input label="NF" value={form.nf ?? ""} onChange={(e) => setForm({ ...form, nf: e.target.value })} />
            <Input label="Data de Entrada" type="date" value={form.data_entrada ?? ""} onChange={(e) => setForm({ ...form, data_entrada: e.target.value })} />
          </div>
          <div className={styles.field} style={{ marginTop: 12 }}>
            <label>Observação</label>
            <textarea rows={2} value={form.observacao ?? ""} onChange={(e) => setForm({ ...form, observacao: e.target.value })} />
          </div>
          <div className={styles.formActions}>
            <Button type="button" variant="secondary" onClick={closeModal}>Cancelar</Button>
            <Button type="submit" loading={saveMut.isPending}>Salvar</Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}

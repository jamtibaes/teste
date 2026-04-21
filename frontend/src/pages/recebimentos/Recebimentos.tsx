import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus, Trash2 } from "lucide-react";
import { recebimentos as api, fornecedores, produtos } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import Badge from "../../components/ui/Badge";
import styles from "../shared/CrudPage.module.css";

const TIPO_OPTIONS = ["compra_empresa", "entrada_distribuidor", "retorno_cliente", "homologacao"];
const CHECKLIST_OPTIONS = ["ok", "danificado", "faltando"];

export default function Recebimentos() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [form, setForm] = useState<any>({ itens: [] });

  const { data = [], isLoading } = useQuery({ queryKey: ["recebimentos"], queryFn: api.list });
  const { data: fornList = [] } = useQuery({ queryKey: ["fornecedores"], queryFn: fornecedores.list });
  const { data: prodList = [] } = useQuery({ queryKey: ["produtos"], queryFn: produtos.list });

  const saveMut = useMutation({
    mutationFn: api.create,
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["recebimentos"] }); close_(); },
  });

  function close_() { setModalOpen(false); setForm({ itens: [] }); }

  function addItem() {
    setForm({ ...form, itens: [...form.itens, { produto_id: "", serial_number: "", patrimonio: "", status_checklist: "ok" }] });
  }

  function removeItem(i: number) {
    setForm({ ...form, itens: form.itens.filter((_: any, j: number) => j !== i) });
  }

  function setItem(i: number, key: string, val: any) {
    const itens = [...form.itens];
    itens[i] = { ...itens[i], [key]: val };
    setForm({ ...form, itens });
  }

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Tipo", accessor: "tipo" as const },
    { header: "Data", accessor: "data_recebimento" as const },
    { header: "NF", accessor: (r: any) => r.nota_fiscal ?? "—" },
    { header: "Itens", accessor: (r: any) => r.itens?.length ?? 0 },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Recebimento</h1>
        <Button size="sm" onClick={() => setModalOpen(true)}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={close_} title="Novo Recebimento" size="lg">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <div className={styles.grid2}>
            <div className={styles.field}>
              <label>Fornecedor</label>
              <select value={form.fornecedor_id ?? ""} onChange={(e) => setForm({ ...form, fornecedor_id: e.target.value ? +e.target.value : null })}>
                <option value="">—</option>
                {fornList.map((f: any) => <option key={f.id} value={f.id}>{f.nome}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Tipo *</label>
              <select value={form.tipo ?? ""} onChange={(e) => setForm({ ...form, tipo: e.target.value })} required>
                <option value="">Selecione...</option>
                {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o.replace(/_/g, " ")}</option>)}
              </select>
            </div>
            <Input label="Data de Recebimento *" type="date" value={form.data_recebimento ?? ""} onChange={(e) => setForm({ ...form, data_recebimento: e.target.value })} required />
            <Input label="Nota Fiscal" value={form.nota_fiscal ?? ""} onChange={(e) => setForm({ ...form, nota_fiscal: e.target.value })} />
          </div>

          <div style={{ marginTop: 8 }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8 }}>
              <strong style={{ fontSize: 13 }}>Itens do Recebimento</strong>
              <Button type="button" size="sm" variant="secondary" onClick={addItem}><Plus size={12} /> Adicionar item</Button>
            </div>
            {form.itens.map((item: any, i: number) => (
              <div key={i} style={{ display: "grid", gridTemplateColumns: "2fr 1fr 1fr 1fr auto", gap: 8, marginBottom: 8, alignItems: "end" }}>
                <div className={styles.field}>
                  {i === 0 && <label>Produto</label>}
                  <select value={item.produto_id ?? ""} onChange={(e) => setItem(i, "produto_id", +e.target.value)} required>
                    <option value="">Selecione...</option>
                    {prodList.map((p: any) => <option key={p.id} value={p.id}>{p.part_number}</option>)}
                  </select>
                </div>
                <Input label={i === 0 ? "Serial" : undefined} value={item.serial_number ?? ""} onChange={(e) => setItem(i, "serial_number", e.target.value)} placeholder="Serial" />
                <Input label={i === 0 ? "Patrimônio" : undefined} value={item.patrimonio ?? ""} onChange={(e) => setItem(i, "patrimonio", e.target.value)} placeholder="Patrimônio" />
                <div className={styles.field}>
                  {i === 0 && <label>Checklist</label>}
                  <select value={item.status_checklist ?? "ok"} onChange={(e) => setItem(i, "status_checklist", e.target.value)}>
                    {CHECKLIST_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
                  </select>
                </div>
                <Button type="button" variant="ghost" size="sm" onClick={() => removeItem(i)} style={{ marginBottom: 0 }}><Trash2 size={14} /></Button>
              </div>
            ))}
          </div>

          <div className={styles.actions}>
            <Button type="button" variant="secondary" onClick={close_}>Cancelar</Button>
            <Button type="submit" loading={saveMut.isPending}>Salvar e Criar Equipamentos</Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}

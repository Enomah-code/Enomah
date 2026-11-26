// Sauvegarde locale des partitions (sur l'appareil, sans compte).
import type { Settings } from './music/pipeline';
import type { RawNote, Score } from './music/types';

export interface Project {
  id: string;
  title: string;
  createdAt: number;
  updatedAt: number;
  /** Partition telle qu'éditée (absente dans les anciennes sauvegardes). */
  doc?: Score;
  /** Notes de l'enregistrement d'origine, pour pouvoir refaire la transcription. */
  raw?: RawNote[];
  settings?: Settings;
}

const KEY = 'kanto.projects.v1';

export function listProjects(): Project[] {
  try {
    const list = JSON.parse(localStorage.getItem(KEY) ?? '[]') as Project[];
    return list.sort((a, b) => b.updatedAt - a.updatedAt);
  } catch {
    return [];
  }
}

export function saveProject(p: Project): void {
  const list = listProjects().filter((x) => x.id !== p.id);
  list.unshift({ ...p, updatedAt: Date.now() });
  localStorage.setItem(KEY, JSON.stringify(list));
}

export function deleteProject(id: string): void {
  localStorage.setItem(KEY, JSON.stringify(listProjects().filter((x) => x.id !== id)));
}

export function newId(): string {
  return Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
}

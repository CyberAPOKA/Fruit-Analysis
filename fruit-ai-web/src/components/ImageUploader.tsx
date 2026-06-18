import { useCallback, useRef, useState, type ChangeEvent, type DragEvent } from 'react'

const ACCEPTED_TYPES = ['image/jpeg', 'image/jpg', 'image/png', 'image/webp']
const MAX_SIZE_BYTES = 5 * 1024 * 1024

interface ImageUploaderProps {
  file: File | null
  previewUrl: string | null
  disabled?: boolean
  onFileSelect: (file: File) => void
  onClear: () => void
  onError: (message: string) => void
}

export default function ImageUploader({
  file,
  previewUrl,
  disabled = false,
  onFileSelect,
  onClear,
  onError,
}: ImageUploaderProps) {
  const [isDragging, setIsDragging] = useState(false)
  const inputRef = useRef<HTMLInputElement>(null)

  const validateAndSelect = useCallback(
    (selectedFile: File) => {
      if (!ACCEPTED_TYPES.includes(selectedFile.type)) {
        onError('Formato inválido. Use JPG, PNG ou WEBP.')
        return
      }

      if (selectedFile.size > MAX_SIZE_BYTES) {
        onError('A imagem deve ter no máximo 5MB.')
        return
      }

      onFileSelect(selectedFile)
    },
    [onError, onFileSelect],
  )

  const handleInputChange = (event: ChangeEvent<HTMLInputElement>) => {
    const selectedFile = event.target.files?.[0]
    if (selectedFile) {
      validateAndSelect(selectedFile)
    }
  }

  const handleDrop = (event: DragEvent<HTMLDivElement>) => {
    event.preventDefault()
    setIsDragging(false)

    if (disabled) {
      return
    }

    const selectedFile = event.dataTransfer.files?.[0]
    if (selectedFile) {
      validateAndSelect(selectedFile)
    }
  }

  return (
    <div className="upload-section">
      <div
        className={`upload-dropzone${isDragging ? ' upload-dropzone--active' : ''}${previewUrl ? ' upload-dropzone--filled' : ''}`}
        onDragOver={(event) => {
          event.preventDefault()
          if (!disabled) {
            setIsDragging(true)
          }
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={handleDrop}
        onClick={() => !disabled && inputRef.current?.click()}
        role="button"
        tabIndex={0}
        onKeyDown={(event) => {
          if (event.key === 'Enter' || event.key === ' ') {
            event.preventDefault()
            inputRef.current?.click()
          }
        }}
      >
        <input
          ref={inputRef}
          type="file"
          accept=".jpg,.jpeg,.png,.webp,image/jpeg,image/png,image/webp"
          onChange={handleInputChange}
          hidden
          disabled={disabled}
        />

        {previewUrl ? (
          <img src={previewUrl} alt="Preview da fruta" className="upload-preview" />
        ) : (
          <div className="upload-placeholder">
            <span className="upload-icon">🍎</span>
            <p>Arraste uma imagem ou clique para selecionar</p>
            <span>JPG, PNG ou WEBP · máx. 5MB</span>
          </div>
        )}
      </div>

      {file && (
        <div className="upload-meta">
          <span>{file.name}</span>
          <button
            type="button"
            className="btn btn--ghost"
            onClick={onClear}
            disabled={disabled}
          >
            Remover
          </button>
        </div>
      )}
    </div>
  )
}

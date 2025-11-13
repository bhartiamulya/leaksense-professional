import React, { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { useMutation } from 'react-query'
import toast from 'react-hot-toast'
import { 
  Upload, 
  Image as ImageIcon, 
  X, 
  Loader2,
  AlertCircle,
  CheckCircle
} from 'lucide-react'
import { api } from '../api/client'
import AnalysisResults from '../components/AnalysisResults'

const UploadImage = () => {
  const [selectedFile, setSelectedFile] = useState(null)
  const [previewUrl, setPreviewUrl] = useState(null)
  const [analysisData, setAnalysisData] = useState(null)

  const analysisMutation = useMutation(api.analyzeImage, {
    onSuccess: (response) => {
      setAnalysisData(response.data)
      toast.success('Analysis completed successfully!')
    },
    onError: (error) => {
      console.error('Analysis error:', error)
      toast.error(error.response?.data?.detail || 'Analysis failed. Please try again.')
    },
  })

  const onDrop = useCallback((acceptedFiles, rejectedFiles) => {
    if (rejectedFiles.length > 0) {
      toast.error('Please upload a valid image file (JPG, PNG, BMP, TIFF)')
      return
    }

    const file = acceptedFiles[0]
    if (file) {
      setSelectedFile(file)
      setAnalysisData(null)
      
      const url = URL.createObjectURL(file)
      setPreviewUrl(url)
    }
  }, [])

  const { getRootProps, getInputProps, isDragActive, isDragReject } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png', '.bmp', '.tiff']
    },
    maxFiles: 1,
    maxSize: 10 * 1024 * 1024, // 10MB
  })

  const handleAnalyze = () => {
    if (!selectedFile) {
      toast.error('Please select an image first')
      return
    }

    analysisMutation.mutate(selectedFile)
  }

  const handleClear = () => {
    setSelectedFile(null)
    setPreviewUrl(null)
    setAnalysisData(null)
    if (previewUrl) {
      URL.revokeObjectURL(previewUrl)
    }
  }

  const handleNewAnalysis = () => {
    setAnalysisData(null)
  }

  if (analysisData) {
    return (
      <AnalysisResults 
        data={analysisData} 
        onNewAnalysis={handleNewAnalysis}
        originalImage={previewUrl}
      />
    )
  }

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      {/* Header */}
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">
          Upload Image for Analysis
        </h1>
        <p className="text-lg text-gray-600">
          Upload images of walls or ceilings to detect structural defects like cracks, 
          water stains, damp patches, and paint bubbles.
        </p>
      </div>

      {/* Upload Area */}
      <div className="card">
        <div
          {...getRootProps()}
          className={`
            dropzone border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-all duration-200
            ${isDragActive && !isDragReject ? 'active' : ''}
            ${isDragReject ? 'reject' : ''}
            ${!isDragActive ? 'border-gray-300 hover:border-primary-400' : ''}
          `}
        >
          <input {...getInputProps()} />
          
          {selectedFile ? (
            <div className="space-y-4">
              <div className="flex items-center justify-center">
                <CheckCircle className="h-12 w-12 text-success-500" />
              </div>
              <div>
                <p className="text-lg font-medium text-gray-900">
                  File Selected: {selectedFile.name}
                </p>
                <p className="text-sm text-gray-500">
                  Size: {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
                </p>
              </div>
            </div>
          ) : (
            <div className="space-y-4">
              <div className="flex items-center justify-center">
                {isDragActive ? (
                  <Upload className="h-12 w-12 text-primary-500" />
                ) : (
                  <ImageIcon className="h-12 w-12 text-gray-400" />
                )}
              </div>
              <div>
                <p className="text-lg font-medium text-gray-900">
                  {isDragActive
                    ? 'Drop the image here...'
                    : 'Drag & drop an image here, or click to select'
                  }
                </p>
                <p className="text-sm text-gray-500">
                  Supports JPG, PNG, BMP, TIFF (max 10MB)
                </p>
              </div>
            </div>
          )}
        </div>

        {/* File Actions */}
        {selectedFile && (
          <div className="mt-6 flex flex-col sm:flex-row gap-4 justify-center">
            <button
              onClick={handleAnalyze}
              disabled={analysisMutation.isLoading}
              className="btn-primary"
            >
              {analysisMutation.isLoading ? (
                <>
                  <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                  Analyzing...
                </>
              ) : (
                <>
                  <Upload className="h-4 w-4 mr-2" />
                  Analyze Image
                </>
              )}
            </button>
            <button
              onClick={handleClear}
              disabled={analysisMutation.isLoading}
              className="btn-secondary"
            >
              <X className="h-4 w-4 mr-2" />
              Clear
            </button>
          </div>
        )}
      </div>

      {/* Image Preview */}
      {previewUrl && (
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">
            Image Preview
          </h3>
          <div className="flex justify-center">
            <img
              src={previewUrl}
              alt="Preview"
              className="max-w-full max-h-96 rounded-lg shadow-sm border border-gray-200"
            />
          </div>
        </div>
      )}


      {/* Analysis Progress */}
      {analysisMutation.isLoading && (
        <div className="card">
          <div className="text-center space-y-4">
            <div className="flex items-center justify-center">
              <Loader2 className="h-8 w-8 text-primary-600 animate-spin" />
            </div>
            <div>
              <h3 className="text-lg font-medium text-gray-900">
                Analyzing Image...
              </h3>
              <p className="text-sm text-gray-600">
                Our AI is examining your image for structural defects. This may take a few moments.
              </p>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-primary-600 h-2 rounded-full animate-pulse-slow" style={{width: '60%'}} />
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default UploadImage

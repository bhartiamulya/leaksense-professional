import React, { useState } from 'react'
import { useQuery } from 'react-query'
import { 
  FileText, 
  Download, 
  Search, 
  Filter,
  Eye
} from 'lucide-react'
import { api } from '../api/client'

const Reports = () => {
  const [searchTerm, setSearchTerm] = useState('')
  const [filterSeverity, setFilterSeverity] = useState('all')
  const [sortBy, setSortBy] = useState('date')

  const { data: reportsData, isLoading, error } = useQuery('reports', api.getReports)
  const reports = reportsData?.data?.reports || []

  const getSeverityColor = (severity) => {
    switch (severity?.toLowerCase()) {
      case 'severe': return 'text-danger-600 bg-danger-100'
      case 'moderate': return 'text-warning-600 bg-warning-100'
      case 'minor': return 'text-success-600 bg-success-100'
      case 'none': return 'text-gray-600 bg-gray-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getPriorityColor = (priority) => {
    switch (priority?.toLowerCase()) {
      case 'high': return 'text-danger-600 bg-danger-100'
      case 'medium': return 'text-warning-600 bg-warning-100'
      case 'low': return 'text-success-600 bg-success-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getSeverityIcon = (severity) => {
    switch (severity?.toLowerCase()) {
      case 'severe': return <AlertTriangle className="h-4 w-4 text-danger-600" />
      case 'moderate': return <Clock className="h-4 w-4 text-warning-600" />
      case 'minor': return <CheckCircle className="h-4 w-4 text-success-600" />
      case 'none': return <CheckCircle className="h-4 w-4 text-gray-600" />
      default: return <CheckCircle className="h-4 w-4 text-gray-600" />
    }
  }

  const filteredReports = reports
    .filter(report => {
      const matchesSearch = report.filename.toLowerCase().includes(searchTerm.toLowerCase())
      return matchesSearch
    })
    .sort((a, b) => {
      switch (sortBy) {
        case 'date':
          return new Date(b.created) - new Date(a.created)
        default:
          return 0
      }
    })

  const handleDownload = async (report) => {
    try {
      const response = await api.downloadReport(report.filename)
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', report.filename)
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(url)
    } catch (error) {
      console.error('Download failed:', error)
      alert('Failed to download report')
    }
  }

  const handleView = (report) => {
    console.log('Viewing report:', report.filename)
    alert(`Viewing ${report.filename}`)
  }

  const stats = {
    totalReports: reports.length,
    highPriority: 0, // Will be calculated from actual report data
    totalDefects: 0, // Will be calculated from actual report data
    avgConfidence: 0 // Will be calculated from actual report data
  }

  return (
    <div className="max-w-7xl mx-auto space-y-8">
      {/* Header */}
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">
          Analysis Reports
        </h1>
        <p className="text-lg text-gray-600">
          View, download, and manage your structural analysis reports
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Total Reports</p>
            <p className="text-2xl font-bold text-gray-900">{stats.totalReports}</p>
          </div>
        </div>

        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">High Priority</p>
            <p className="text-2xl font-bold text-gray-900">{stats.highPriority}</p>
          </div>
        </div>

        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Total Defects</p>
            <p className="text-2xl font-bold text-gray-900">{stats.totalDefects}</p>
          </div>
        </div>

        <div className="card">
          <div>
            <p className="text-sm font-medium text-gray-500">Avg Confidence</p>
            <p className="text-2xl font-bold text-gray-900">{stats.avgConfidence}%</p>
          </div>
        </div>
      </div>

      {/* Filters and Search */}
      <div className="card">
        <div className="flex flex-col md:flex-row gap-4 items-center justify-between">
          <div className="flex flex-col sm:flex-row gap-4 flex-1">
            {/* Search */}
            <div className="relative flex-1 max-w-md">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
              <input
                type="text"
                placeholder="Search reports..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="input pl-10"
              />
            </div>

            {/* Sort */}
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="input min-w-32"
            >
              <option value="date">Sort by Date</option>
            </select>
          </div>
        </div>
      </div>

      {/* Reports List */}
      <div className="space-y-4">
        {isLoading ? (
          <div className="card text-center py-12">
            <div className="spinner mx-auto mb-4"></div>
            <p className="text-gray-600">Loading reports...</p>
          </div>
        ) : filteredReports.length > 0 ? (
          filteredReports.map((report, index) => (
            <div key={index} className="card hover:shadow-lg transition-shadow">
              <div className="flex items-center justify-between">
                <div className="flex items-start space-x-4 flex-1">
                  <div className="p-2 bg-gray-100 rounded-lg">
                    <FileText className="h-6 w-6 text-gray-600" />
                  </div>
                  
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center space-x-3 mb-2">
                      <h3 className="text-lg font-semibold text-gray-900 truncate">
                        {report.filename}
                      </h3>
                      <span className="inline-flex px-2 py-1 text-xs font-medium rounded-full text-success-600 bg-success-100">
                        COMPLETED
                      </span>
                    </div>
                    
                    <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-sm text-gray-600">
                      <div className="flex items-center">
                        <Calendar className="h-4 w-4 mr-1" />
                        {new Date(report.date).toLocaleDateString()}
                      </div>
                      <div className="flex items-center">
                        <Clock className="h-4 w-4 mr-1" />
                        {report.time}
                      </div>
                      <div className="flex items-center">
                        <FileText className="h-4 w-4 mr-1" />
                        {(report.size / 1024).toFixed(1)} KB
                      </div>
                    </div>
                  </div>
                </div>

                <div className="flex items-center space-x-2 ml-4">
                  <button
                    onClick={() => handleDownload(report)}
                    className="btn-primary"
                    title="Download Report"
                  >
                    <Download className="h-4 w-4" />
                  </button>
                </div>
              </div>
            </div>
          ))
        ) : (
          <div className="card text-center py-12">
            <FileText className="h-12 w-12 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-medium text-gray-900 mb-2">
              No Reports Found
            </h3>
            <p className="text-gray-600 mb-6">
              {searchTerm 
                ? 'No reports match your search criteria.' 
                : 'You haven\'t generated any reports yet. Upload and analyze images to create reports.'}
            </p>
            {!searchTerm && (
              <div>
                <a href="/upload" className="btn-primary">
                  Upload Image
                </a>
              </div>
            )}
          </div>
        )}
      </div>

    </div>
  )
}

export default Reports
